# 固定实场中的单点剂量和一次硬删除

**研究推导，待复核。** 将[两点证明的条件消元](../continuation/ising/pair.md#条件图上的一步消元)从硬删除推广到任意非负时间剂量。保留的场方向可以很多。关键是衰减损失使用一份随旧投影变化的权，而最优预测系数使用另一份权。下文的方差界同时保留这两份权。

## 结论

有限铁磁单位球面图，分量数 $N\ge3$。允许有任意实外场 $h_i$，全部属于同一个空间 $E$，余维 $d=N-\dim E\ge2$。在 $d=2$ 时另要求存在 $E$ 中的单位向量 $b$，使 $b\cdot h_i\le0$ 对所有 $i$ 成立。给定 $y$。取 $e\in E^\perp$ 为单位向量，记
$$
 V(i,j)=2\langle(e\cdot s_i)(e\cdot s_j)\rangle,\qquad
 V_u(i,j)=\int e^{-u T_y}\,d\mu_{ij},\qquad 0\le u\le\infty .
$$
$\mu$ 是[空轴的普通桥](../../continuity/predict-ward.md#一任意共同的观测集)，总质量 $V(i,j)$，步权为 $J_{ij}/2$，$T_y$ 为在 $y$ 的全部实际停留。每份余图配分中，边和外场都带上相应的实际半径。$u=\infty$ 只留不触及 $y$ 的路。有实对称矩阵序
$$
 \boxed{\qquad
     V_u\succeq V-\frac{u\,V_{\cdot y}V_{y\cdot}}{1+u V_{yy}} .
       \qquad}                                                       \tag{1}
$$
允许任意带号测试，包括在 $y$ 处的标签。$u$ 有限时右边即 $(V^{-1}+u e_y e_y^\top)^{-1}$，$e_y$ 是位置坐标向量。指标集里没有 $y$ 的图无需作此消元。

回到零场图，取两处不同点 $x,y$，用同一单位 $V$，并用上标 $x$ 表只保留避开 $x$ 的路。则
$$
 \boxed{\qquad
   V_u^x\succeq
       V^x-\frac{u V^x_{\cdot y}V^x_{y\cdot}}{1+u V^x_{yy}}
     \succeq \lim_{\lambda\to\infty}
             (V^{-1}+\lambda e_xe_x^\top+u e_y e_y^\top)^{-1}.
   \qquad}                                                          \tag{2}
$$
第一式只需固定 $s_x$，在剩下的点上用 $h_i=J_{ix}s_x$ 作 (1)。给定 $s_x$ 的各空轴核均与其方向无关，按照一般[实色直接路](../../continuity/real-wick.md#被标记的一条路)的展开，避开给定点即排除场腿，时间权仍在原桥上。第二式用零场下的单点硬删除和右边关于输入矩阵的单调性，后者由在删去 $x$ 的行列后取两次逆可见。

## 在 $y$ 保留方向及一枚源

记 $\nu=d/2$，$\alpha=N/2$。先固定一张实测试表 $f$，令 $M=\sum_i f_i s_i$。给定 $s_y$ 在 $E$ 上的投影 $z$，写
$$
     s_y=z+r n,\qquad r^2=1-|z|^2,\qquad n\in E^\perp,\quad |n|=1.
$$
在未归一积分中保留 $y$ 的外场权和跨出 $y$ 的边，加一项 $a\cdot M$，其中 $a\perp E$，并固定 $s_y$ 不积分。所得记为 $P(z,v,w)$，$v=a\cdot s_y$，$w=a\cdot a$。下文 $P,P_v,P_{vv}$ 未注明时在 $(z,0,0)$ 计算。允许 $f_y\ne0$，它只给乘子 $e^{f_y v}$。

定义
$$
   Z=\int r^{d-2}P\,dz,\qquad d\pi(z)=\frac{r^d P(z)}{\int r^d P\,dz}dz,\qquad
   m=P_v/P,\quad D=-\partial_v^2\log P,\quad H=-\nabla_z^2\log P .
$$
积分都在开单位球，$\dim E=0$ 时取一点。由[单列荷源凹性](../../phase-diagram/charge.md)有
$$
       2b'\cdot\nabla m\le (b')^\top H b'+D
                    \quad(b'\in E),\qquad H\succeq0,\quad D\ge0 .    \tag{3}
$$
具体地在所求导的点 $z_0$，若 $d\ge3$，选单位向量 $c$ 在 $E$ 上投影为 $z_0$，与两根固定正交空轴 $e,e'$ 均垂直。若 $d=2$，由 $z_0$ 沿 $b$ 到达单位球面取 $c$。令 $\zeta=e+\mathrm i e'$，在复双线性内积下代换
$$
        h_i'=h_i+\tfrac12 h_i\cdot(z-c)\zeta,\qquad
        s_y'=c+\bar\zeta,\qquad a'=\tfrac12 v\zeta.
$$
外向量内积不变，且 $a'\cdot a'=0$，故得到 $P(z,v,0)$。这一点可对每项球面积分按配对检查。对 $y$ 以外的图，除固定实场 $h_i+J_{iy}c$ 外，两列荷源为 $(h_i\cdot(z-c)+v f_i)/2$ 和 $J_{iy}$，它们在 $(z_0,0)$ 都非负。于是 $\log P(z,v,0)$ 的联合 Hessian 半负定，$y$ 自身场只给对数的仿射项。详见[固定一列角度的证明](../continuation/ising/pair.md#同时保留角度和一个带号源)。由二次型即得 (3)。

## 保留 $y$ 的时间

定义
$$
      W_\nu(x)=\int_0^x e^{-s}(1-s/x)^\nu\,ds
         =\nu\int_0^1(1-v)^{\nu-1}(1-e^{-xv})\,dv .
$$
置 $W_\nu(0)=0,\ W_\nu(\infty)=1$。有
$$
 \begin{aligned}
      V_{yy}&=\frac{\int r^d P\,dz}{\nu Z},
       & V(f,y)&=V_{yy}\int m\,d\pi,\\
      (V-V_u)(f,f)&= V_{yy}\int W_\nu(u r^2)(m^2-D)\,d\pi .
 \end{aligned}                                                       \tag{4}
$$
第一行由旋转及一次微分，利用 $e\cdot s_y$ 的条件二次矩为 $r^2/d$。第二行在无外场时是[单点 Beta 律](../armmass/sweep.md#指定一点的条件占时)，在有场时被积函数的 $m^2-D$ 不要求逐点非负。

以下证明第二行。允许各点平方半径 $q_i>0$，所有边、场和磁标签均取实际半径。把各量乘未归一配分和 $\prod q_i^{\alpha-1}$ 后按 $q$ 作 Laplace 变换。置 $R=V_{\rm site}\setminus\{y\}$ 为剩余点集，
$$
  C=(\operatorname{diag}(\lambda_i)_{i\in R}-J_{RR}/2)^{-1},
   \quad j=(J_{iy})_{i\in R},\quad
  \xi=j^\top Cj/4,\quad b_0=h_y+j^\top C h_R/2,\quad
  g=f_y+f_R^\top Cj/2.
$$
各 Laplace 参数充分大。先只对 $R$ 变换。在 $q_y=1$ 时，对 $P$ 在 $R$ 积分的结果是
$$
              C_* e^{\xi+b_0\cdot z+gv+w f_R^\top C f_R/4},
$$
由实高斯完成平方可见，$C_*$ 与 $s_y,v,w$ 无关。这里对 $P$ 本身只需乘 $R$ 上的径向幂，它已含图的方向配分。

再看含 $y$ 的变换。记 $\Phi_N(t)=\int e^{t s^1}d\sigma(s)$，$d\sigma$ 为单位球面均匀概率。未加磁标签时，变换为
$$
 C_*\int_0^\infty Q^{\alpha-1}
                  e^{-(\lambda_y-\xi)Q}\Phi_N(\sqrt Q\,|b_0|)\,dQ .
$$
按[裸路的 Laplace 公式](../twoplane/tilt.md#负二次势和两条路)，未归一的 $V_u(f,f)$ 的变换为上式乘
$$
                f_R^\top C f_R+\frac{g^2}{\lambda_y-\xi+u}.
$$
实场已在未读配分里，空轴路径不接场腿。该乘子正是只把 $u$ 加在开路算子的 $y$ 对角以后作 Schur 补。取 $V-V_u$，在 $y$ 上作一次卷积并令 $q_y=1$，得到
$$
 C_*g^2 e^\xi\int_0^1 (1-e^{-us})(1-s)^{\alpha-1}
                         \Phi_N(\sqrt{1-s}\,|b_0|)\,ds .
$$
展开投影到 $E$ 的球面密度，令 $c_E$ 为 $\int c_E r^{d-2}dz=1$ 的常数，则
$$
    (1-s)^{\alpha-1}\Phi_N(\sqrt{1-s}\,|b_0|)
       =c_E\int_{|z|^2<1-s} (r^2-s)^{\nu-1}e^{b_0\cdot z}\,dz .
$$
把 $s$ 积去给 $r^d W_\nu(u r^2)/\nu$。前面的 $g^2$ 把对 $P$ 的变换换成对 $P_{vv}$ 的变换。按剩余参数反演，除去 $c_E Z$，即得 (4)。变换的绝对收敛和连续性可由所引文的逐项单纯形积分得到，额外的实场至多给 $e^{\sum |h_i|\sqrt{q_i}}$。因此反演在正半径的任一点有效。

## 带两份权的方差比较

取 $0<u<\infty$，写
$$
       x=u(1-|z|^2),\qquad W=W_\nu(x),\quad
       d\mu=W\,d\pi,\qquad \lambda=1/W .
$$
则
$$
 \boxed{\qquad
      \int (m^2-D)\,d\mu
          \le \frac{\big(\int m\,d\pi\big)^2}
                         {1+\nu\int x^{-1}d\pi} .
       \qquad}                                                       \tag{5}
$$
右端分母为 $1+1/(u V_{yy})$。先把 $\pi$ 限在半径 $1-\epsilon$ 的球上再归一，以下证明对每个截断成立。令 $L=-\log(d\mu/dz)$，则 $L''=H+B$，其中
$$
 B=-\nabla_z^2\log(x^\nu W_\nu(x))
     =2u(\lambda-1)I+\frac{W_\nu'(x)}{W^2}\nabla x\,\nabla x^\top .
$$
这来自两式
$$
       (\log(x^\nu W_\nu(x)))'=\frac1W-1,\qquad
                 W_\nu'(x)=1-W-\nu W/x ,
$$
直接对 $x^\nu W_\nu(x)=\int_0^x e^{s-x}s^\nu ds$ 求导即可。$B$ 正定，由第二个积分表示 $W'_\nu(x)>0$。秩一项本身就给出
$$
   Q-A \ \ge\ \int\frac{1-W_\nu'(x)}{W^2}\,d\mu
              =1+\nu\int x^{-1}d\pi,\qquad
   Q=\int\lambda^2 d\mu,\quad
   A=\int(\nabla\lambda)^\top B^{-1}\nabla\lambda\,d\mu.              \tag{6}
$$
若 $E$ 零维，直接用 $\lambda\ge1+\nu/x$ 即证 (5)。

取 $c=\int m\,d\mu$，使 $\int(m-c\lambda)d\mu=0$。以零法向导数解
$$
          -\Delta\psi+\nabla L\cdot\nabla\psi=m-c\lambda,
                  \qquad p=\nabla\psi .
$$
同[剩余半径的证明](../continuation/ising/pair.md#剩余半径的权)，在截断球上用光滑正密度的 Neumann 解。两次分部积分，因边界第二基本型非负，
$$
          \int p^\top(H+B)p\,d\mu\le\int(m-c\lambda)^2 d\mu .
$$
以 $p$ 代 (3) 的 $b'$，积分并用 $m$ 作一次分部积分，得
$$
     2\int m(m-c\lambda)d\mu
       \le\int(m-c\lambda)^2 d\mu+\int D\,d\mu-\int p^\top Bp\,d\mu .
$$
令 $j=\int m\,d\pi$。于是
$$
 \begin{aligned}
    \int(m^2-D)d\mu&\le c^2 Q-\int p^\top Bp\,d\mu,\\
    (j-cQ)^2&=\left(\int p\cdot\nabla\lambda\,d\mu\right)^2
                           \le A\int p^\top Bp\,d\mu .
 \end{aligned}
$$
将 $c^2 Q-(j-cQ)^2/A$ 对 $c$ 取最大值，结果为 $j^2/(Q-A)$。$A=0$ 时直接代入 $j=cQ$。由 (6) 证得 (5)。去掉截断时 $m,D$ 有界，$\int x^{-1}d\pi$ 有限。由 (4) 得 (1)，再由连续性补上两端点。

这个计算在有若干已固定的方向时仍能条件使用。若这些方向还要一起积分，$V(f,y)/V_{yy}$ 可以依赖它们；(2) 中只有一个旧方向才自动消去这种依赖。[逐点反例](../fock/leaf.md#逐点迭代不能推广)表明不能对任意旧表直接平均剩余的预测系数。这里未得到同时在多个点任加有限剂量的整体 Schur 比较。
