# 有序周期盒中整条开迹的时间和步数极限

研究推导，待复核。三维最近邻，$N\ge3$ 固定，$\alpha=N/2$，$b=1+\alpha$，固定有序逆温 $\beta$。在偶周期立方盒中取[第一份开迹律](depletion.md#两种按时间取根的律)，即以点积二点为权选有序端点对，再抽完整配对路，不先按时间取根。体积记作 $V$。在沿 $X$ 的纯态 $\nu$ 中取
$$
       A=\nu(X_0^2-Y_0^2),\qquad
           d=3\beta\,\nu(X_0X_{e_1}-Y_0Y_{e_1}),
$$
其中 $Y$ 是任意横轴。两者严格正，见[闭环的两种长度 (1)–(2)](../../../ising-to-o-n/work/phase-diagram/loop.md#无色闭环)。

## 结论

以 $\ell$ 记全部停留时间，$k$ 为总步数，允许重访。有
$$
       \boxed{\qquad
                (\ell/V,k/V)\Longrightarrow (A,d)B,
                        \qquad B\sim\mathrm{Beta}(1,\alpha).
                  \qquad}                                           \tag{1}
$$
在取根律中，开迹和对角闭迹均将 $B$ 换为 $\mathrm{Beta}(2,\alpha)$。两段若只读总时间和总步数，则上述取根极限向量按同一份独立均匀比例切开。

还有整条开迹的同步估计。置 $s_j(t)$ 为 $[0,t]$ 在 $j$ 的停留时间，$n_e(t)$ 为在此段通过无向边 $e$ 的次数。取任意预定的实权 $|f_j|,|g_e|\le1$，允许随体积变化，记
$$
        \bar f=V^{-1}\sum_j f_j,\qquad
          \bar g=(3V)^{-1}\sum_e g_e.
$$
则在开迹原律下依概率有
$$
 \boxed{\quad
  \frac1V\sup_{0\le t\le\ell}\left(
     \left|\sum_j f_j s_j(t)-\bar f t\right|
     +\left|\sum_e g_e n_e(t)-\frac dA\bar g t\right|\right)
                      \longrightarrow0 .
       \quad}                                                        \tag{2}
$$
取根后的两份律亦有 (2)。这里允许在看见路径之后选取任意一个时间点，不允许届时再选空间权。以下先证明时间分布，再用两轴相反倾斜证明 (2) 并补上步数。

## 从闭环选取一处时间

取[普通无色闭环图](../../../ising-to-o-n/work/phase-diagram/partition.md#一定理)，每条正长度闭环 $L$ 的步数记为 $k_L$，在位置 $i$ 的访问次数为 $n_i(L)$，$n_i=\sum_L n_i(L)$。给定离散闭环，在每一点独立地将单位时间按 Dirichlet 分布分配给该点全部访问及一个空余项。每次访问的参数为一，空余项的参数为 $\alpha$。记 $w_i(L)$ 为 $L$ 在 $i$ 分得的时间，$w_L=\sum_i w_i(L)$。于是
$$
     \mathbb E[w_L\mid\text{离散图}]
           =t_L:=\sum_i\frac{n_i(L)}{\alpha+n_i},\qquad
            \mathbb E\sum_L(w_L-t_L)^2\le V.
$$
后一式只用各点独立及单点各份的平方和至多一。

[第二份未取根的对角闭迹律](depletion.md#两种按时间取根的律)可用这张图生成。均匀选一个点和其中的均匀时刻。若选到某条 $L$ 的访问段，便从这个时刻沿该圈走一周，起始段切为头尾两段。此时 $\ell=w_L$。若选到空余项，则所得路径只有零步，停留时间至多一。

说明这一读取。记 $M=\operatorname{diag} z-J/2$，$J$ 已含实际键强。按[时间密度变换](../inequality/erase.md#主子式的变换)，无源因子为
$$
 \det(M)^{-\alpha}
   =\left(\prod_i z_i^{-\alpha}\right)
      \exp\left(\alpha\sum_{n\ge1}\frac1n
         \operatorname{Tr}\big[(\operatorname{diag}(z)^{-1}J/2)^n\big]\right).
$$
这给有向有起点的正长度圈，每个带 $\alpha/n$ 和各步 $J/2$，圈的无序集合取指数级数。忘掉方向、起点后与普通配对图一致。具体地，先把每条边的副本编号，每个配对圈有 $2n$ 个有向起点，把每次访问的因子 $1/2$ 从实际步上移到球面配对分母，剩余圈权 $2\alpha=N$。即使步列有周期，编号后也逐个选取起点和方向。各次访问的 $z_i^{-1}$ 取时间积分，空余 $z_i^{-\alpha}$ 给密度 $t^{\alpha-1}/\Gamma(\alpha)$，条件到每点总时间为一正是所述 Dirichlet 律。

以时长在某一访问内取点，所得时长乘子由将该段切成两段的积分给出。标出一个出发位置恰消掉圈的 $1/n$，留下 $\alpha$ 和闭迹步权，未选圈仍给无源因子。这就是从该点到自身的开迹时间密度。空余情形的零步密度也一致，因为
$\alpha\int_0^a(a-s)^{\alpha-1}ds=a^\alpha$。这证明上述读取。

## 两次时间取样

由[闭环长度的联合二阶矩](../../../ising-to-o-n/work/phase-diagram/loop.md#无色闭环)，
$$
        \mathbb E\sum_L
             \left(\frac{w_L}V-\frac Ad\frac{k_L}V\right)^2\to0 .
$$
由[零场闭环的分拆律](../../../ising-to-o-n/work/phase-diagram/partition.md#一定理)，按步数从大到小的宏观圈满足 $k_L/V\Rightarrow dP_j$，其中 $(P_j)$ 是 $\mathrm{PD}(0,\alpha)$。以上结论均针对固定有序温度的零场偶周期，未使用正场开链的长度极限。

第一次取样是上节的对角闭迹。再按本条路径的时间取根，若不限制根的位置，就是用 $\ell$ 对闭迹重新加权。故对任意连续 $\psi$ 在 $[0,1]$ 上有
$$
 \begin{aligned}
    \widehat{\mathbb E}_2\psi(\ell/V)
     &=\frac{\mathbb E\sum_L(w_L/V)^2\psi(w_L/V)+O_\psi(V^{-1})}
                {\mathbb E_2[\ell/V]}\\
     &\longrightarrow b\,\mathbb E\sum_j P_j^2\psi(A P_j)
                  = b\,\mathbb E[B\psi(A B)] .
 \end{aligned}                                                       \tag{3}
$$
分母趋于 $A^2/b$，见[取根质量 (4)–(5)](depletion.md#两种按时间取根的律)。分子的固定有限项用联合收敛，其余平方和用剩余最大项乘 $\sum w_L/V\le1$，令截断名次增大即可。最后的等式是分拆律按质量取样的 Beta 分布，也可由[分拆的矩 (10)](../../../ising-to-o-n/work/phase-diagram/partition.md)先对各次幂读取。

在[第三轴补偿 (1)](compensate.md#任意点数的统一比较)中取两段各处 $\lambda_j^\pm=u/V$、$w_e^\pm=1$。总量 $c=2u$，故开迹的取根时间也有 (3) 的极限。再用 $\mathbb E_1[\ell/V]\to A/b$，对未取根的开迹有
$$
          \mathbb E_1[(\ell/V)\psi(\ell/V)]
                   \longrightarrow A\,\mathbb E[B\psi(A B)].
$$
这确定了零以外的极限律，且 $AB$ 的分布已占满概率一，故没有多余零点质量。

## 任意前缀的二次式

给定实权 $a_j,g_e$，置
$$
 \begin{aligned}
 R(t)&=\sum_j a_j s_j(t)+\sum_e g_e n_e(t),\\
 D&=\sum_j a_j(X_j^2-Z_j^2)
          +\sum_{e=ij}\beta g_e(X_iX_j-Z_iZ_j).
 \end{aligned}
$$
这里 $Z$ 是与 $X,Y$ 都垂直的一根轴。对前述两种路律 $l=1,2$，有
$$
 \boxed{\quad
   \mathbb E_l R(\ell)^2+
       V^{-1}\mathbb E_l\int_0^\ell R(t)^2\,dt
                 \le C_{\beta,N}\left(\langle D^2\rangle
                                         +\sum_e g_e^2\right).
         \quad}                                                       \tag{4}
$$
所用常数在固定有序温度、充分大周期上适用。特别地，不对空间权取绝对值后再计算 $D$。

证明在原球面测度上插入
$$
 L(u)=\exp\left[u\sum_j a_j(X_j^2-Z_j^2)+
      \sum_{e=ij}\beta\left((e^{ug_e}-1)X_iX_j+
                                     (e^{-ug_e}-1)Z_iZ_j\right)\right].
$$
对固定两个端点 $x,y$ 和取根地点 $i$，有
$$
      G_{xy}\mathbb E_{xy}\int_0^\ell
               \mathbf1_{\eta_t=i} R(t)^2dt
         \ \le\ 4\alpha\langle X_x X_iY_i Y_y L''(0)\rangle .        \tag{5}
$$
事实上，取[分开的两段变换](compensate.md#切开实际配对路)，用 $X$ 轴作前段，用不倾斜的 $Y$ 轴作后段。在 $X$ 上的逆矩阵给前段乘 $e^{uR(t)}$。两轴 $X,Z$ 的配分也随 $u$ 改动。其乘积在零点的一阶导数为零，二阶导数是正测度的 Laplace 变换。为见最后一句，取两份行列式因子的对数，按上节的圈级数展开。正长度圈的两种方向倾斜分别乘 $e^{uR_L}$ 和 $e^{-uR_L}$，其中 $R_L$ 用整条圈的时间与步数，故二阶项来自 $R_L^2\ge0$。空余对角项的两份对数为
$-\tfrac12\log(z_j-u a_j)-\tfrac12\log(z_j+u a_j)$，二阶导数为 $a_j^2/z_j^2$，也是正变换。指数化后零点的一阶项已相消，故未改的无源因子只卷积一个非负余项。其余逆矩阵也都是正变换。取回各点单位平方半径即得 (5)。这些求导只需在充分大的实 $z$ 附近使用绝对收敛的游走展开，正余项带有原来的 $U$ 因子，卷积在正半径处连续。

不取根时同理用 $X_x X_y$ 及一份逆矩阵，得到
$G_{xy}\mathbb E_{xy} R(\ell)^2\le N\langle X_x X_y L''(0)\rangle$。而
$$
    L''(0)=D^2+\beta\sum_{e=ij}g_e^2(X_iX_j+Z_iZ_j).
$$
端点平均所需的归一化分别为 $\chi/V\to m^2>0$ 及一。取平均后在 (5) 对 $i$ 再作空间平均即证 (4)。

## 同步到全时段

先说明对平移得到的固定光滑局部二次测试 $F_j$ 及任意一致有界实权 $a_j$，
$$
  V^{-1}\sum_j a_j F_j
     -\left(V^{-1}\sum_j a_j\right)V^{-1}\sum_j F_j
                     \longrightarrow0\quad\text{于 }L^2 .          \tag{6}
$$
将格盒分成边长 $R$ 的小块，余层在固定 $R$ 时相对体积趋零。在每个小块用整盒的 $F$ 均值作扣除。按二范数三角，只需控制单个小块的归一化偏差，对所给的权取上确界。固定 $R$ 先送周期，因[整盒经验态](../../../ising-to-o-n/work/phase-diagram/loop.md#局部与整盒的磁化方向)的联合极限，小块的扣除值变成均匀取向纯态的对应均值。固定 $R$ 的权在有限维紧集内，故可一致传递。最后用[选向纯态的块涨落 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md)第一档，归一化后的二范数为 $O(R^{-1/2})$，送 $R\to\infty$。这一步没有直接在零场有限周期使用需要正场的估计。

在 (4) 先取 $a_j=f_j-\bar f,\ g=0$，由 (6) 得 $\langle D^2\rangle=o(V^2)$。再取 $a_j=-(d/A)\bar g$ 与所给的 $g_e$。由三种方向分别用 (6)，并在整盒经验态极限中使用
$$
       \nu_e(X_0^2-Z_0^2)=A(e_X^2-e_Z^2),\qquad
       \beta\,\nu_e(X_0 X_{\mathbf e_j}-Z_0 Z_{\mathbf e_j})
                           =(d/3)(e_X^2-e_Z^2),
$$
仍有 $\langle D^2\rangle=o(V^2)$。这里 $e$ 是纯态方向，$\mathbf e_j$ 是格轴。

因此两种差都在终时除以 $V$ 后趋零，且 $\int_0^\ell R(t)^2dt/V^3\to0$ 于均值。第一种差对时间一致 Lipschitz，起点零，即得全程上确界除以 $V$ 趋零。第二种先对 $0\le g_e\le1$ 处理。其非线性部分是非降阶梯函数，扣除的直线斜率一致有界。若在某时刻低于 $-\epsilon V$，则往前有长度至少 $c_\epsilon V$ 的一段低于 $-\epsilon V/2$。若高于 $\epsilon V$，往后同样成立，除非终点仍高于 $\epsilon V/2$。两者都已排除。一般实权拆成正负两份，得到 (2)。取根后的律由 $\ell/V\le1$ 和均值极限严格正继承这个结论。

最后取 $g_e=1$，有 $k/V-(d/A)\ell/V\to0$，证成 (1)。在只读总长时，给定取根后的路径，根时刻在 $[0,\ell]$ 上均匀。若固定根所在位置，由平移不变性，只读总长和切分长度的分布不变。这就给出两段的联合极限。以上结果未控制低于体积阶的热亏损，仍需区分步数均值和取走该路径时其它副本数的变化。
