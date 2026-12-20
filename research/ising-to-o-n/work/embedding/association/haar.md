# 整体转角平均以后的二端恒等式

有限铁磁 XY 图，零外场，任意两个不同点 $o,g$。记 $\mathbb E$ 为此图期望，$m=\mathbb E(s_o\cdot s_g)$。对[全对齐盒](director.md)，将全部边界外邻收成同一点 $g$，保留所有跨界耦合，便有 $m=m_n$。相对于 $g$ 的角度场仍为原对齐盒律。下列各式都保留 $g$ 的自由转角。

令 $X_i,Y_i$ 是两条正交轴坐标，$t_i=X_i^2$，**包括 $t_g$**。记
$$
 P_{ij}=\mathbb E[X_iX_j\mid t],\qquad
 Q_{ij}=\mathbb E[Y_iY_j\mid t],\qquad
 A=P_{og},\qquad B=Q_{og}=A(1-t).
$$
条件于 $t$ 后的符号律是独立的两色零场 Ising。写
$$
 K_{jk}=P_{jk}Q_{jk},\qquad
 D_{jk}=\operatorname{Cov}(X_oX_g,X_jX_k\mid t),\qquad
 U_{jk}=D_{jk}Q_{jk},\qquad
 L_j=P_{oj}Q_{gj}+P_{gj}Q_{oj}.
$$
$D,U,K,L$ 逐项非负，$D_{jj}=U_{jj}=0$。用下标记对 $t$ 的偏导。$A$ 在闭盒上光滑，因为对每个 $r_i=\sqrt{t_i}$，其分子分母为偶整函数，且实轴上分母为正。$A_j\ge0$，$B_j\le0$。以下体积、图、耦合均固定时才作微分。

## 无边界项的二阶式

对任意 $C^1$ 向量测试 $H(t)$ 和 $C^2$ 标量测试 $F(t)$，
$$
 \boxed{\begin{aligned}
   2\mathbb E[H^{\mathsf T}K\nabla A]
     &=2\mathbb E\sum_{jk}U_{jk}\partial_k H_j
                                    +\mathbb E\sum_j L_j H_j ,\\
   \mathbb E[(\nabla F)^{\mathsf T}K\nabla A]
     &=\mathbb E\sum_{jk}U_{jk} F_{jk}
                               +\tfrac12\mathbb E[(A-B)F].
 \end{aligned}}                                                     \tag{1}
$$
坐标中包含两端，因而没有需要控制的显式外角导数。两条式子均没有误差。

设上点为所有自旋角同时增加的导数。则 $\dot X_i=-Y_i$，$\dot Y_i=X_i$，$\dot t_i=-2X_iY_i$，$\ddot t_i=2(1-2t_i)$。任意光滑函数的全导数期望为零。对
$$
                 (X_oX_g-A)\sum_j H_j X_jY_j
$$
微分并取平均，导数落在 $X_jY_j$ 上时只给 $t$ 的函数，与前面因子正交。其它项用两色条件独立即得第一式。另一方面
$$
 \begin{aligned}
  4\mathbb E[(\nabla F)^{\mathsf T}K\nabla A]
      &=\mathbb E[\dot A\dot F]
       =\mathbb E[(X_oX_g-A)\ddot F]
                   -\mathbb E[\ddot{(X_oX_g)} F].
 \end{aligned}
$$
第二项以 $\ddot{(X_oX_g)}=2(Y_oY_g-X_oX_g)$ 代入，第一项中 $\ddot t_j$ 的项仍正交，得第二式。由两式相减也有一阶公式
$$
                   \mathbb E[L^{\mathsf T}\nabla F]
                              =\mathbb E[(A-B)F].                   \tag{2}
$$

## 按水平分解

置
$$
  V=(\nabla A)^{\mathsf T}K\nabla A,\quad
  S=\sum_{jk}U_{jk} A_{jk},\quad
  W=(\nabla A)^{\mathsf T}U\nabla A,\quad
  J(s)=\tfrac12\mathbb E[(A-B)\mathbf1_{\{A>s\}}].
$$
有 $0\le J(s)\le m/4$。确实 $A,B$ 同律，$\mathbb E A=\mathbb E B=m/2$，且交换两轴后
$$
       4J(s)=\mathbb E[(A-B)(\mathbf1_{\{A>s\}}-\mathbf1_{\{B>s\}})].
$$
另有 $0\le W\le(\sqrt{t_o t_g}-A)V$。下界逐项成立，上界对
$(\sum_j A_j X_jY_j)^2$ 与 $X_oX_g$ 的条件协方差使用 $X_oX_g\le\sqrt{t_o t_g}$ 得到。

把带权测度 $V\,d\mathbb P,S\,d\mathbb P,W\,d\mathbb P$ 按 $A$ 推前为 $\lambda_V,\lambda_S,\gamma$，其中 $\lambda_S$ 可有符号。则 $\gamma$ 有有界变差密度 $u$，以右连续版本写为
$$
 \boxed{\begin{aligned}
    u(s)&=(\lambda_V-\lambda_S)((s,\infty))
                                 -\int_s^\infty J(z)\,dz ,\\
    (\lambda_V-\lambda_S)((s,t])+u(t)-u(s)&=\int_s^t J(z)\,dz .
 \end{aligned}}                                                     \tag{3}
$$
事实上，在 (1) 第二式取 $F=\psi(A)$，以 $\psi(z)=\int_0^z h(x)\,dx$，得
$$
                (\lambda_V-\lambda_S)(h)-\gamma(h')
                              =\int h(z)J(z)\,dz .
$$
这给出实线上的分布导数，利用各测度均支在 $[0,1]$ 得 (3)。特别是对任意下尾，$\lambda_V([0,s])-\lambda_S([0,s])\le ms/4$，右侧随水平长度线性变小。

还可以不用 $S$ 读取余下的绝对连续源。由 (2)，
$$
          \mathbb E[L^{\mathsf T}\nabla A\,\delta_A(ds)]=2J(s)\,ds .
                                                                    \tag{4}
$$
因此大角变差若是从 $A$ 的某一窄水平带产生，其有符号输运量却仍有该带宽乘 $m/2$ 的上界。

## 强磁化时每个水平的穿越

回到对齐盒的自由鬼点图。假定沿一列 $m=m_n\downarrow0$ 有
$\Lambda_n(a_0^2)\ge c m$，记号同[无向直线判据](director.md)。存在固定 $d>0$，使任意 $0<s<t<d$ 都有以下性质。以 $I=[s,t]$，存在 $b_n\to\infty$，使对所有非负 Borel 函数 $h$，
$$
 \boxed{\qquad
        \mathbb E[\mathbf1_{\{A\in I\}} |\dot A|\, h(A)]
                          \ge b_n m \int_I h(z)\,dz.
 \qquad}                                                           \tag{5}
$$
特别地，对任意可测子集 $E\subset I$，
$$
       \lambda_V(E)\ge \frac{s b_n^2}2 m |E|^2 ,
                                                                    \tag{6}
$$
其中 $|E|$ 是长度。对任何固定非空开水平带，$\lambda_V$ 除以 $m$ 后必发散。与之相反，(4) 的对应质量除以 $m$ 后保持有界。

**证明。** 把自旋相对于鬼点写成原对齐盒自旋，鬼点角独立均匀。对固定相对构形，考察角 $\theta$ 使得第一色读数为[角变差中的投影](angular-cost.md#逐角公式)，即鬼点的投影为 $\cos\theta$。在第一象限，
$$
                A(\theta)=\cos\theta\ a_\theta(t^\theta).
$$
这是因为第一色符号二点可在固定鬼点符号正后读取。取足够小的第一象限固定区间，使 $\cos\theta\ge1/2$。由[强磁化事件的二阶矩下界](director.md#各轴的二阶矩)，可选 $d>0$ 使此区间每一固定角上 $A(\theta)\ge d$ 的概率至少为 $c' m$，$c'>0$ 与角无关。

在此区间取任意有限个连续相邻且不交内部的小区间 $[\theta_{j+1},\theta_j]$，可使各对端点之差为 $\pi$ 的二进有理数倍，分母至少八，角本身也取 $\pi$ 的有理倍数。由[强事件互斥](director.md#两个反射的限制)，每个小区间上
$$
       \Pr\{A(\theta_j)\ge d,\ A(\theta_{j+1})<s\}
                            \ge c' m-o(m).
$$
在此事件上 $A$ 沿该区间至少完整穿越一次 $I$。先对连续非负 $h$，用其在 $I$ 上的原函数并取全变差，给出 $\int_I h$ 的下界。将这些区间相加，再对相对构形和均匀鬼角积分。区间数任意，故可取趋于无穷的 $b_n$，且只由上述事件概率决定。通过有限测度比较便有 (5) 的 Borel 版本。最后用 $\mathbb E[(\dot A)^2\mid t]=4V$ 和 $\Pr(A\in I)\le m/(2s)$ 作 Cauchy–Schwarz 得 (6)。

由于 $\mathbb E(AB)=\tfrac18\mathbb E\cos(2\theta_o-2\theta_g)\le m^2/8$，在上述强水平带内还有 $J(s)\ge c'' m$ 对充分大的 $n$ 成立。等式使用两色条件独立及整体转角，末界见[二端傅里叶系数](../../os/terminal.md)。下界取 $A\ge d$ 的部分，并用 $\mathbb E[B\mathbf1_{A>s}]\le m^2/(8s)$。因此 (4) 中的源确实是 $m$ 阶。式 (3) 表明，控制 (5) 所需的正二阶项仍是带有 $U_{jk}$ 的混合导数项，单独的正源估计不能排除强分支。
