# 两个真实温度之间的投影分部与端点下界

研究推导，待复核。取三维最近邻，$N=3$ 或 $4$。下文从较小逆温度 $\beta$ 的真实周期律出发，固定一张每点一个实数的表，改在较大逆温度 $\theta$ 用相应条件角律。比较包含两张**真实边缘密度之比的梯度**。在有序 $\beta$，改变条件角以后，即使原方向使相应横向分量的宏观投影为零，也有定量的宏观增益。由此得到一条只在原有序分支上需要的端点估计。尚未证明 $\theta$ 本身有序。

## 记录

取边长 $L$ 的偶环面，$t$ 为任意正逆温度。构造三维单位向量 $R_i=(x_i,y_i,z_i)$。

* $N=3$ 时 $R_i=s_i$。
* $N=4$ 时把 $s_i$ 记成两个复坐标 $(v_i,w_i)$，令
  $$
       x_i=|v_i|^2-|w_i|^2,\qquad
                    y_i+\mathrm i z_i=2v_i\bar w_i .
  $$

两种选择的 $x_i$ 先验均为 $[-1,1]$ 上均匀律。后者是 Hopf 映射，对应的共同转动可在两个复坐标上作同一个酉变换得到。记 $\mu_t$ 为 $x$ 整表的周期律，$p_t$ 为它相对先验乘积的密度。条件于 $x$，三分量余下一个圆周，四分量余下两个独立圆周。它们的半径依次为
$$
    \sqrt{1-x_i^2}\quad\text{或}\quad
      \sqrt{(1+x_i)/2},\quad\sqrt{(1-x_i)/2}.
$$
每一张圆周图在边 $ij$ 用 $t$ 乘相应两端半径之积。以 $G^\alpha_{ij}(t,x)$ 指单位圆方向的点积均值，$\alpha$ 遍历一张或两张图。置
$$
        K_{ij}^t(x)=\mathbb E_t[y_i y_j\mid x]
            =\tfrac12\sqrt{(1-x_i^2)(1-x_j^2)}
                          \prod_\alpha G^\alpha_{ij}(t,x).
$$
四分量的乘积用两份独立零场角律及其共同转角对称。各 $K^t$ 是正半定矩阵。特别地，对 $0<\beta<\theta$，
$$
                K_{ij}^\theta\ge K_{ij}^\beta,\qquad
                 K_{ii}^\theta=K_{ii}^\beta,
                                                                    \tag{1}
$$
由圆周 Ginibre。第一条按元素读取。

## 精确的两个温度比较

写 $S=\log(p_\theta/p_\beta)$。对任意光滑函数 $F(x)$，
$$
    \boxed{\qquad
       \mu_\beta\!\left[\nabla F^{\mathsf T} K^\theta\nabla S\right]
                =\mu_\beta\!\left[
                    \sum_{ij}(K^\theta-K^\beta)_{ij}\partial_{ij} F
                              \right].
           \qquad}                                                   \tag{2}
$$
交换两温，把等式两边变号，得到用 $\mu_\theta$ 积分、左边改用 $K^\beta$ 的相同公式。特别 $F$ 的异点混合偏导都非负时，两种比较都非负。对四分量，$F$ 可取**任意**正温度表下的 $\log p$，还允许各条边的正强度不同。这由两张圆周配分的[格条件](../../../ising-to-o-n/work/continuity/permanent.md#对较高维度的推论)得到。

为证 (2)，使共同转动的生成元 $D$ 满足 $Dx_i=y_i,\ Dy_i=-x_i$。三分量用通常转动，四分量可取 $Dv_i=w_i/2,\ Dw_i=-v_i/2$。转动分部给出
$$
     \mu_t\!\left[\sum_{ij}K^t_{ij}\partial_{ij} F-\sum_i x_i\partial_iF\right]=0.
$$
再将 $D F$ 乘任意记录测试 $H$ 后分部，右侧变为 $-\mu_t[\nabla H^{\mathsf T}K^t\nabla F]$，左侧是原括号乘 $H$ 后积分。取 $t=\theta,H=p_\beta/p_\theta$，再减去 $t=\beta$ 的原式即得 (2)。各密度光滑至边界，因圆周积分的展开只保留各点偶次半径，对三分量还要乘 $e^{t\sum_{ij}x_i x_j}$。在固定有限图上均严格正。

令 $f$ 为任意非负权表，总和一，写
$$
       M=f^{\mathsf T}x,\qquad
       B=f^{\mathsf T}(K^\theta-K^\beta)f,\qquad
       U=f^{\mathsf T}K^\theta\nabla S .
$$
于是 $B\ge0$，对一切光滑 $H$ 有
$$
               \boxed{\qquad \mu_\beta[H(M)U]
                            =\mu_\beta[H'(M)B].\qquad}              \tag{3}
$$
这给出每一个上尾的非负号 $\mu_\beta[\mathbf1_{M>u}U]\ge0$。它控制的是密度比梯度沿角二点矩阵给出的向量方向的分量。直接把左侧 $U$ 换成 $S$ 或以 $S$ 重权并没有这条恒等式。

## 有序方向下的条件角增益

现假定 $\beta$ 有序。下文 $\beta,\theta$ 在正紧区间，$\delta=\theta-\beta>0$。写
$$
 A=\begin{cases}
       m_*(\beta),&N=3,\\
       \nu_T(T_0^2-Y_0^2),&N=4 ,
      \end{cases}
$$
其中 $\nu_T$ 为沿 $T$ 轴的纯态，$Y$ 为任一垂直轴。四分量有 $m_*(\beta)^4\le A\le m_*(\beta)^2$。对磁化方向 $e$ 记
$$
                    n=R(e),\quad u=n_1,\quad
                    \nu_e R_i=A n .
$$
这由共同转动及单点二次张量分解可得。$e$ 均匀时 $u$ 在 $[-1,1]$ 均匀。

在 $\nu_e$ 下取记录 $x$，此时 $K^t$ 中的每个条件圆周二点均用无限格自由极限。设 $f$ 取边长 $r$ 的立方盒内均匀权，$B=B_r$。存在只依赖正紧区间的 $c>0$，使
$$
     \boxed{\quad
        \liminf_{r\to\infty}\nu_e B_r
           \ge c A^2\big[\delta(1-u^2)+\delta^2\big] .
          \quad}                                                     \tag{4}
$$
下文实际给出在端点附近、$r$ 足够大后一致的下界。在 $\theta$ 无磁化的假设下，(4) 仍成立。这里必须保留条件表来自 $\beta$ 这一点。

### 在真实记录上辨认二点

由[平稳环境中的圆周比较](../../../ising-to-o-n/work/continuity/environment.md#结论)，在每个 $\nu_e$ 下所给的记录中，条件圆周的自由与正边界点积几乎处处相同，且等于任意相应平稳联合 Gibbs 律的条件点积。所用边强几乎处处严格正。两块时，可先把另一块角也作为环境，依次使用此结论。因此
$$
 \nu_e[f^{\mathsf T}K^\beta f]=
 \begin{cases}
    \tfrac12\nu_e\big[(\sum_i f_i y_i)^2+(\sum_i f_i z_i)^2\big],& N=3,\\
    2\sum_{a,b=1}^2\nu_e\big[(\sum_i f_i v_i^a w_i^b)^2\big],& N=4,
 \end{cases}                                                         \tag{5}
$$
上标为复坐标的两个实分量。第二式只用各自的实点积，没有要求给定记录时两张无限格角律独立。由 Jensen，(5) 至少是 $A^2(1-u^2)/2$，由遍历性趋于此值。

先将相应有限记录公式在固定 $r$ 下送 $L\to\infty$，则关于任意连续的有限记录测试，$K^t$ 的期望趋于按均匀 $e$ 平均的上述环境读数，$t$ 可为 $\theta$ 或 $\beta$。确实，环面局部律由[球面分类及整盒自旋](../../../ising-to-o-n/work/phase-diagram/loop.md#局部与整盒的磁化方向)收敛到均匀混合。在任一固定大盒中，给定半径后的角二点夹在该盒自由值与正边界值之间，两端均为连续有限记录函数。先让环面增大再让此盒增大，用平稳环境结论夹逼即可。

### 不在两个端点时

对单位圆周，正边图连通、各点总边强有界时，有
$$
  G_{ij}^\alpha(\theta,x)
          \ge (1+c_0\delta)\,G_{ij}^\alpha(\beta,x),\qquad i\ne j.     \tag{6}
$$
确实，只把 $i$ 点的星乘共同倍数，固定 $i$ 方向，便是把与它相连的各点场同时放大。[端点响应](../../../ising-to-o-n/work/phase-diagram/star.md#二非负场下的比较)的证明逐字适用于单个圆周，因为该处唯一使用的平面内正性已经是 Ginibre。其下界 $w$ 在场能有界时有正下界。其余边用 Ginibre 增大即可。再取自由极限。由 (5)、(6) 且对角损失至多 $1/(2r^3)$，
$$
               \liminf_{r\to\infty}\nu_e B_r
                         \ge c_1\delta A^2(1-u^2) .                  \tag{7}
$$

### 两端附近也有增益

三分量把 $e$ 放在第一、二坐标平面内，从正或负第一轴向第二轴量角 $\phi\in[0,\pi/2]$，故 $|u|=\cos\phi$。四分量把 $e$ 放在两个复坐标的实轴所张平面，从较长的一块向另一块量角 $\phi\in[0,\pi/4]$，故 $|u|=\cos(2\phi)$。取
$$
       v=\min\{\pi/16,\log(\theta/\beta)/(12\beta)\}.
$$
当 $\phi\le\pi/8$，把原方向再向内转 $v$ 得到 $e'$。由[原纯态间的平方振幅耦合 (2)](../../../ising-to-o-n/work/phase-diagram/rotation.md#一结论)，可耦合两份全格坐标平方记录，使任一所用的条件圆周半径满足
$$
                       \theta r_i^2(e)\ge\beta r_i^2(e').
$$
三分量的 $x$ 是带号量，$K$ 仅使用它的平方，故无须耦合该符号。于是圆周 Ginibre、两端半径因子及 (5) 给出
$$
     \nu_e[f^{\mathsf T}K^\theta f]\ \ge\
           (\beta/\theta)^d\, A^2(1-u'^2)/2,\qquad
       d=\begin{cases}1,&N=3,\\2,&N=4,\end{cases}                    \tag{8}
$$
$u'=R(e')_1$。为核对 $\phi$ 较小时的差，令 $b=1$ 或 $2$ 与上式 $d$ 相同。对 $\phi\le\epsilon$，有
$$
   \sin^2(b(\phi+v))-\sin^2(b\phi)\ge c_2(\phi v+v^2),\qquad
   [1-(\beta/\theta)^d]\sin^2(b\phi)\le C\delta\phi^2.
$$
取 $\epsilon$ 足够小且用 $v\asymp\delta$，再由 (5) 的极限减去原值，即得该区间上 $\liminf\nu_e B_r\ge c_3 A^2(\delta\phi+\delta^2)$。此处对固定 $\beta$ 的 (5) 收敛关于 $e$ 一致，因为只有固定次数的共同转动矩阵要乘在同一个纯态的有限个块均值上。在 $\phi\ge\epsilon$ 时 (7) 已足够。合并证明 (4)。

## 质量集中在有序投影的边界

回到有限周期 $U=U_{L,r}$，$f$ 为上节盒平均。对光滑非降 $H$，(3)、(4) 给出
$$
 \boxed{\quad
  \liminf_{r\to\infty}\lim_{L\to\infty}
        \mu_\beta[H(M)U]
   \ \ge\ \frac{c}{2A}\int_{-A}^A
       H'(s)\big[\delta(A^2-s^2)+\delta^2 A^2\big]\,ds .
          \quad}                                                     \tag{9}
$$
确实，固定 $r$ 的极限只用 (3) 右侧，故由第五式后面的夹逼可取到。各 $\nu_e$ 下，$M\to Au$，且 $0\le B\le1$，再用 Fatou。取在 $A$ 点附近从零升到一的 $H$，第二项不随过渡带缩小而消失。

进一步，固定 $\beta<\theta$ 及有序 $\beta$。对每个 $1<p\le\infty$，有
$$
       \boxed{\qquad
         \liminf_{L\to\infty}\|U_{L,r}\|_{L^p(\mu_\beta)}
                         \ \ge\ c_{\beta,\theta,p} r^{1-1/p}
                    \qquad(r\ \text{充分大}).
          \qquad}                                                    \tag{10}
$$
将 $U_{L,r}$ 先给定 $M$ 取条件均值，仍有同一下界。

为证 (10)，由[两阶共同旋转 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md)，
$$
                  \nu_e[(M-Au)^2]\le C_\beta
                         \left[r^{-2}+(1-u^2)r^{-1}\right].          \tag{11}
$$
事实上 $n\cdot R_i$ 关于 $e$ 的共同转动一阶导数的均值为零，因为 $R(e)=n$ 在单位球上。故沿 $n$ 的分量在所引结果中用第二档，正交分量用第一档，而从 $n^\perp$ 投向第一轴的系数为 $\sqrt{1-u^2}$。

令 $w=C_*/r$，$C_*$ 足够大，依赖这对温度。取非负光滑 $H$，在 $A-2w$ 以下为零，在 $[A-w,A+w]$ 上 $H'=1/w$，处处 $0\le H'\le1/w$，在 $A+2w$ 以上为常数。按取向均匀混合，$H(M)\ne0$ 的概率至多 $C_{\beta,\theta}/r$。确实 $1-u\le4w/A$ 这段的长度已有此界，在其余部分对 (11) 用四阶矩版本再用 Markov，积分
$$
       C_\beta\int_{4w/A}^{2}
                       \frac{(r^{-2}+z/r)^2}{z^4}\,dz
                        =O_{\beta,\theta}(1/r).
$$
反之在 $1-u\le w/(2A)$ 时，由 (4) 的端点一致下界，$\nu_e B_r\ge c A^2\delta^2$。由 (11)，$|M-A|>w$ 的概率至多 $C_\beta(C_*^{-2}+C_*^{-1})$。取 $C_*$ 足够大，便有 $\nu_e[H'(M)B_r]\ge c A^2\delta^2/(2w)$。积分该段并用 (3)，得到 $\lim_{L\to\infty}\mu_\beta[H(M)U]\ge c_{\beta,\theta}>0$。又 $H$ 一致有界，Hölder 即给 (10)。

## 剩余问题

(9) 的测试几乎处处可只读一个标量。把参数表本身换到 $\theta$ 时，若 $m_*(\theta)=0$，$M$ 将趋于零，读取边界的那些测试在新律下均消失。因此两个温度间的比较不能只给 (3) 左侧在旧律下的方向符号，还要控制记录概率的变化。(10) 也排除了直接把这个方向分量作为在旧律下一致有高阶矩的量。在两个温度都有序时仍会出现这种增长。
