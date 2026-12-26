# 第一荷真实变温的两个模长与正项

研究推导，待复核。三维零场最近邻单位球面，$N\ge2$ 固定，正方形周期截面面积 $B=L^2$，先取时间无穷。沿用[长周期的能量差](filter.md)，$K$ 是对称单步转移，$\lambda$ 为首值，$\psi_0$ 为正首函数，按层先验均方归一。写 $E=E_1$，$c=e^{-E/2}$。取第一荷首副本在真空空间的实协变向量 $F_s(s)$，满足
$$
          P F_s=c^2 F_s,\qquad \pi_s |F_s|^2=1,
                        \qquad \pi_s(ds)=\psi_0(s)^2\,d\sigma(s).
$$
这里 $s$ 是单层构形，$\sigma$ 为乘积球面先验。协变指 $F_s(gs)=g F_s(s)$，$g\in O(N)$。可由[最高荷首副本](filter.md#各阶的首副本与谱隙上界)的投影取得，并选与层均值 $M$ 的内积非负。极限结论均允许[全部偶宽](even.md)。

## 结论

在相邻两层 $s,t$ 间加一张真实观测 $z=\beta(s+t)+\sqrt\beta\,\xi$，$\xi$ 逐点独立标准高斯。写 $\pi_z$ 为其边缘，定义
$$
 \begin{gathered}
      F_z(z)=c^{-1}\mathbb E(F_s(s)\mid z),\qquad
      G_s=|F_s|^2,\quad G_z=|F_z|^2,\qquad
      \pi_s G_s=\pi_z G_z=1,\\
      J=\pi_z\|\nabla F_z\|_{\mathrm{HS}}^2,\qquad
      H(s)=\sum_{\{i,j\}\ {\rm 层内近邻}}s_i\cdot s_j,\qquad
      U(z)=\beta^{-1}z\cdot\mathbb E(s\mid z).
 \end{gathered}
$$
对所有真实键同时求逆温度导数，
$$
       \boxed{\quad
       -E'=J+\operatorname{Cov}_{\pi_s}(G_s,H)
                         +\operatorname{Cov}_{\pi_z}(G_z,U).
       \quad}                                                       \tag{1}
$$
固定有序点，$m=m_*(\beta)$，$\rho$ 为体刚度，$a$ 为体最近邻点积，$A=m^2/\rho$。有
$$
 \boxed{\begin{aligned}
      \pi_s(G_s-1)^2+\pi_z(G_z-1)^2&=o(L^{-1}),\\
      \mathbb E(G_s-G_z)^2+\mathbb E|F_s-F_z|^4&=o(B^{-1}),\\
      \liminf_L J/E&\ge
          \frac{A}{2}+
                 \frac{2(\rho-\beta m^2)^2}
                         {\rho[N\beta+2\beta^2(1+a-2m^2)]}.
 \end{aligned}}                                                      \tag{2}
$$
首两行中的两张表使用同一对 $(s,z)$。剩余协方差只读两个标量模长平方。它们在有序点都趋于常数，但 (1) 除以 $E$ 后还须支付面积阶。

例如，若有序分支有有限右端，固定其内 $\alpha$，令 $\gamma$ 在分支内趋向右端。则
$$
 \lim_{\gamma\uparrow\text{右端}}\liminf_L
     \int_\alpha^\gamma
       \frac{-\operatorname{Cov}_{\pi_s}(G_s,H)
             -\operatorname{Cov}_{\pi_z}(G_z,U)}{E}\,d\beta
                                      =+\infty .                     \tag{3}
$$
因为 $B E\to(N-1)/(2\rho)$，只在两端用此式，积分 $E'/E$ 的极限为 $\log(\rho_\alpha/\rho_\gamma)$。见[刚度与磁化同时消失 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#荷谱与相图)。在任意固定内段上还可对 $J/E$ 用 Fatou 代入 (2)。这一步没有改变时间与横宽的取极限次序。

## 两种层上的转移

写 $\nu_\beta$ 为 $z$ 的中心高斯先验，每坐标方差 $\beta$。取从自旋到高斯的核
$$
                   D(z,s)=e^{z\cdot s+\beta H(s)/2-\beta B/2}.
$$
则 $K=D^*D$。置 $\Psi=D\psi_0$，真空的 $(s,z)$ 联合律为
$$
        \lambda^{-1}\psi_0(s)D(z,s)\Psi(z)\,d\sigma(s)d\nu_\beta(z).
$$
所以 $\pi_z=\lambda^{-1}\Psi^2\nu_\beta$，给定 $z$ 后 $s,t$ 为两份独立同律样本。由首副本方程，
$$
      \mathbb E(F_s\mid z)=c F_z,\qquad
      \mathbb E(F_z\mid s)=c F_s ,
$$
也给出 $F_z$ 的归一化。后文用交替转移 $\mathcal P$，即以相同概率先选层的类型，再在此联合律上来回作条件期望。它在 $\bar\pi=(\pi_s\oplus\pi_z)/2$ 上自伴，非零谱为 $P$ 非零谱的正负平方根。协变向量 $F=(F_s,F_z)$ 是 $c$ 的本征向量。

## 真实温度导数

先只对层内键强求导，乘在 $K$ 的左右两侧各一半，故 $\partial\log(\lambda_1/\lambda)$ 给出 (1) 的自旋层项。再改跨层强度为 $v$，在 $D$ 中只把常数 $-\beta B/2$ 改为 $-vB/2$，高斯先验方差取 $v$。在当前点取导数时固定自旋层的首向量，使用相应特征值的导数公式。在第一荷副本上可对 $N$ 个归一坐标取平均。对高斯方差求导即施以 $\Delta_z/2$ 后积分。因为
$$
       \Delta\Psi=B\Psi,\qquad
       \Delta(\Psi F_z)=B\Psi F_z,\qquad
       \nabla\log\Psi=R(z):=\mathbb E(s\mid z),
$$
常数项消去，两种对数导数之差为
$$
             J+\pi_z(\nabla G_z\cdot R)
                        +\operatorname{Cov}_{\pi_z}(G_z,|R|^2).
$$
中项必须保留。按 $\pi_z$ 的密度分部，有
$$
       \pi_z(\nabla G_z\cdot R)
        =-\operatorname{Cov}_{\pi_z}
                  \big(G_z,B+|R|^2-z\cdot R/\beta\big).
$$
故得 (1)。固定宽度下，首函数在紧自旋空间连续且 $\psi_0$ 严格为正，所需高斯微分及分部均由至多指数线性的增长控制。

## 第一、二荷控制模长

以下计算也适用于只取自旋层的单步转移。此处先用 $\mathcal P$。对平稳一步的两个向量写 $x=F_s(s)$，$y=F_z(z)$，并置
$$
           u=\tfrac12|x-y|^2,\qquad
           R_4=\bar\pi |F|^4,\qquad
           D_G=\tfrac12\mathbb E(G_s-G_z)^2 .
$$
用 $c$ 的本征方程，在两层次序上对称平均后，
$$
 \begin{aligned}
       \mathbb E (x\cdot y)^2
              &=(2c-1) R_4+D_G/2+\mathbb E u^2,\\
       \langle T,(1-\mathcal P)T\rangle
              &=2(1-c)R_4-\frac{N+2}{2N}D_G-\mathbb E u^2,
            \qquad T=FF^{\mathsf T}-|F|^2 I/N .
 \end{aligned}
$$
首式将 $x\cdot y=(|x|^2+|y|^2)/2-u$ 展开，用 $\mathbb E[(|x|^2+|y|^2)(x\cdot y)]=2cR_4$。次式用矩阵 Hilbert–Schmidt 内积。$T$ 属于二次球谐类型，故后一行至少为 $(1-e^{-E_2/2})(N-1)R_4/N$。于是有有限宽度的界
$$
     \boxed{\quad
      \frac{N+2}{2N}D_G+\mathbb E u^2
         \le \left[2(1-c)-\frac{N-1}N(1-e^{-E_2/2})\right]R_4 .
     \quad}                                                         \tag{4}
$$
右边方括号由[固定荷系数](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md#定理)为 $o(1/B)$。

$G=|F|^2$ 是共同旋转不变量，去掉常数后没有非平凡球谐分量，且在两种层上的均值均为一。故由[非角向谱隙 (1)](filter.md#结论)，$D_G\ge(\pi-o(1))(R_4-1)/L$，这里的 $\pi$ 为圆周率。与 (4) 合用先有 $R_4-1=o(1/L)$，再有 $D_G+\mathbb E u^2=o(1/B)$。得 (2) 的前两行，特别这些估计无需预设第一荷首函数比的一致高阶界。

## 观测均值方向的微分

以下 $\nabla_i F_z$ 是 $N\times N$ 矩阵，作用于第 $i$ 个观测的增量。直接微分给
$$
                 \nabla_i F_z=c^{-1}\operatorname{Cov}(F_s,s_i\mid z).
$$
用 $M=B^{-1}\sum_i s_i$，有
$$
    \pi_z\sum_i\operatorname{Tr}\nabla_i F_z
     =c^{-1}B(1-c^2)\,\pi_s(F_s\cdot M)
                        \longrightarrow (N-1)m/(2\rho).              \tag{5}
$$
这里 $\pi_s(F_s\cdot M)\to m$ 是[方向投影](even.md#传到迹范数)的固定第一阶，结合所选符号。

沿 $BJ$ 的下极限子列可假定 $BJ$ 有界。记 $v=F_z/|F_z|$，零点任取。则
$$
           \pi_z\sum_i v^{\mathsf T}(\nabla_i F_z)v=o(1).
$$
事实上在 $|F_z|\ge1/2$ 上用
$$
         v\cdot(F_s-F_z)=
            (G_s-G_z-|F_s-F_z|^2)/(2|F_z|)
$$
及 (2) 前两行，得到这一纵向差在该事件上的二阶范数为 $o(B^{-1/2})$。而 $\mathbb E|B M-\mathbb E(B M\mid z)|^2=O(B)$，因为它等于两侧层和之差平方均值的一半，见[单步增量 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md#一时间频带与无限格)。把两者代入条件协方差公式，Cauchy 给 $o(1)$。其余事件的概率趋零，直接用 $BJ$ 有界即可。

以 $H_0$ 记对观测位置取水平平均再重复的正交投影，$H_1=1-H_0$。由 (5) 去掉纵向分量，矩阵 Cauchy 给
$$
                 \liminf_L B\,\pi_z\|\nabla F_z H_0\|_{\mathrm{HS}}^2
                          \ge \frac{(N-1)m^2}{4\rho^2}.
                                                                      \tag{6}
$$
这里把 $\nabla F_z$ 看成从整张观测到 $\mathbb R^N$ 的线性映射，$\|\nabla F_z H_0\|_{\mathrm{HS}}^2=B^{-1}\|\sum_i\nabla_i F_z\|_{\mathrm{HS}}^2$。

## 其余频率的微分

$T$ 现遍历内部坐标平面的单位转动生成元。由共同转动的协变性，
$$
   \sum_T \pi_z (T F_z)\cdot\nabla F_z[Tz]=N-1 .
$$
把 $z$ 换成 $H_0 z$ 时，左边趋于 $(N-1)\beta A$。确实 $\bar z-2\beta m v\to0$ 于二阶范数，由层均值的方向逼近、单步增量和 $\mathbb E|F_s-F_z|^2=2(1-c)$ 得到。并有 $|F_z|-1\to0$ 于四阶范数，$\bar z$ 的任一固定阶范数有界。因此
$$
          \sum_T(TF_z)(T\bar z)^{\mathsf T}
                     =2\beta m(I-vv^{\mathsf T})+o_{L^2}(1).
$$
将此式与 $\sum_i\nabla_i F_z$ 配对，用 $BJ$ 有界、(5) 和纵向差趋零，即得所称极限。

对其余部分，逐点矩阵的范数满足
$$
        \Big\|\sum_T (T f)(T w)^{\mathsf T}\Big\|_{\mathrm{HS}}^2
           = |f|^2 |w|^2 + (N-2)(f\cdot w)^2
           \le (N-1)|f|^2 |w|^2 .
$$
又 $B^{-1}\pi_z[G_z |H_1 z|^2]\to N\beta+2\beta^2(1+a-2m^2)$。由 $G_z-1$ 的二阶收敛及高斯矩可先去掉 $G_z$，再用最近邻点积均值的体极限和 $\pi_z|\bar z|^2\to4\beta^2m^2$。真空层链的局部极限平移不变，故这里用[同一平移不变态分类](../../input/README.md#哪些温度必须分清)即可。对 $H_1$ 的角导数使用 Cauchy，
$$
          \liminf_L B\,\pi_z\|\nabla F_z H_1\|_{\mathrm{HS}}^2
                \ge \frac{(N-1)(1-\beta A)^2}
                              {N\beta+2\beta^2(1+a-2m^2)}.
$$
与 (6) 相加，再除以 $B E$ 的极限，得 (2) 末行。
