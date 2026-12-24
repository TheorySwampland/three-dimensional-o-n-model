# 有格条件的正 Stein 核及梯度的两端

**研究推导，待复核。** 从逐点条件分位构造逐项非负的 Stein 核。它不一定对称。若线性量分成两个递增函数，采用它们的斜率时有一个交叉方差下界。这一步只用条件分位递增，适用于[两块振幅](../../os/vector/cluster.md#振幅单调差与正链权)的 $N=3,4$，无需 W。与[多层凸截断](../arrival/rectify.md)合用时，下面的位置权必须把几乎全部质量放在梯度的两个端点。

## 一份正核

令 $x=(x_1,\ldots,x_n)$ 的律 $\mu$ 有格条件。假设密度为逐点 Beta 密度的乘积再乘闭立方体上严格正的光滑函数。允许先作任意坐标重排。取独立均匀数 $U_1,\ldots,U_n$，以 $U_k$ 取给定 $x_1,\ldots,x_{k-1}$ 后 $x_k$ 的条件分位，得到 $x=\Psi(U)$。由条件似然比的单调性及条件格条件，已有的坐标增加时，以后的条件分位不减。于是 $\Psi$ 逐坐标不减，在开立方体内光滑可逆。写
$$
       J_{ik}(U)=\partial_{U_k}\Psi_i(U)\ge0 .
$$
当 $k>i$ 时此项为零。以下出现的导数沿开区间积分，端点可由单调极限得到。

给定前缀 $a=(U_1,\ldots,U_{k-1})$ 及 $0<u<v<1$。在第 $k$ 个位置取 $u,v$，余下各坐标共用一份独立均匀尾表 $b$。对读数 $P$ 写
$$
      \Delta_k P=P(\Psi(a,v,b))-P(\Psi(a,u,b)),
           \qquad \overline{\Delta_k P}=\mathbb E_b\Delta_k P.
$$
以 $\mathcal I$ 表示先对 $0<u<v<1$ 用 $du\,dv$ 积分，再按各自前缀平均，最后对 $k$ 求和。定义
$$
       M_{ji}(\Psi(U))=\sum_k J_{ik}(U)
                   \int_{0<u<U_k<v<1}\overline{\Delta_k x_j}\,du\,dv .
$$
右侧的前缀取 $U$ 的相应前缀。则 $M_{ji}\ge0$，对任意闭立方体上光滑函数 $P$，
$$
          \boxed{\qquad
       \operatorname{Cov}(x_j,P)=
                     \mathbb E\sum_i M_{ji}(x)\partial_i P(x).
                   \qquad}                                         \tag{1}
$$
特别 $\mathbb E M_{ji}=\operatorname{Cov}(x_j,x_i)$。

事实上对任意 $P,Q$，按依次读均匀数的鞅正交分解，
$$
       \operatorname{Cov}(P,Q)
              =\mathcal I \big[\overline{\Delta_k P}\,
                                    \overline{\Delta_k Q}\big].
                                                                    \tag{2}
$$
在每一步，给定前缀后的一变量协方差等于两个独立取值的差乘积的一半。把这两个取值排序即给 $u<v$ 的积分。在 $Q=x_j$ 时用
$$
         \overline{\Delta_k P}
             =\mathbb E_b\int_u^v
                   \sum_i J_{ik}(a,t,b)\partial_i P(\Psi(a,t,b))\,dt .
$$
代入 (2)，换积分顺序即得 (1)。绝对收敛先对 $P=x_i$ 用正性，其余用有界导数。

## 两个递增函数

设 $w_i>0$，$H=\sum_i w_i x_i$。设 $F,G$ 光滑、逐坐标不减且 $F+G=H$，允许加减常数。记
$$
          S_i=\partial_i F/w_i,\quad 0\le S_i\le1,\quad
          D=\operatorname{Cov}(F,G),\qquad
          d\Lambda(i,x)=w_i\sum_j w_j M_{ji}(x)d\mu(x).
$$
总质量 $\|\Lambda\|=\operatorname{Var}H$，且
$$
       \boxed{\qquad
          \int S\,d\Lambda=\operatorname{Cov}(H,F),\qquad
           \int S(1-S)\,d\Lambda\ \le D .
              \qquad}                                              \tag{3}
$$
其中 $S(i,x)=S_i(x)$。另一份分拆若用 $S'_i=\partial_i F'/w_i\in[0,1]$，则
$$
       \left|\operatorname{Cov}(F,F')-\int S S'\,d\Lambda\right|
                  \le\sqrt{D\,\operatorname{Var}H}/2 .              \tag{4}
$$
同样，$F'$ 的归一导数只要求有界时，右侧的 $1/2$ 可换成该导数绝对值的上界。

具体地，置 $A=\overline{\Delta_k H}$。$A>0$ 时，用
$$
             \frac{1}{A}\,w_i J_{ik}(a,t,b)
                            \mathbf1_{u<t<v}\,dt\,db
$$
在 $i,t,b$ 上取概率 $\pi$，并令 $x=\Psi(a,t,b)$。$A=0$ 的项丢弃。以 $p=\pi S$ 表平均斜率，则
$$
        \overline{\Delta_k F}=A p,\qquad
        \overline{\Delta_k G}=A(1-p),\qquad
        \int T\,d\Lambda=\mathcal I[A^2\pi T]
$$
对任意有界 $T=T(i,x)$ 成立。由 (2) 即得
$$
      D=\mathcal I[A^2 p(1-p)]
        =\int S(1-S)\,d\Lambda
                         +\mathcal I[A^2\operatorname{Var}_\pi S].
                                                                    \tag{5}
$$
(4) 左侧是 $\mathcal I[A^2\operatorname{Cov}_\pi(S,S')]$ 的绝对值，用 (5) 及 Cauchy 即可。特别若 $D\to0$ 且 $\operatorname{Var}H$ 有界，则 $\Lambda$ 只在 $S$ 趋零或趋一的地方保留质量。同一条 $k,a,u,v$ 上按 $\pi$ 独立取两份位置与输入，两个斜率之差在 $A^2$ 加权下的平方积分也趋零。若 $F'-F$ 的方差趋零，(3)、(4) 又给出
$$
                      \int |S-S'|^2\,d\Lambda\to0 .
$$
确实两枚平方分别用相应的一次项上控，交叉项用 (4)，再用 $\operatorname{Cov}(F,H-F')\to0$。

## 可逆热流给出的另一份正核

同一模型先把每个振幅截到 $[\epsilon,1-\epsilon]$ 并归一，以下各量均在这份律下计算。对固定有限图，$\epsilon$ 可取得任意小。取 $V=\log(d\mu/dx)$，$c_{ij}=\partial_i\partial_j V$ 在 $i\ne j$ 时非负。令
$$
         L=\Delta+\nabla V\cdot\nabla,\qquad
           u^P=\nabla(-L)^{-1}(P-\mathbb EP)
$$
采用 Neumann 边界。定义
$$
      u_i=u_i^H,\qquad p_i=u_i^F/u_i,\qquad
           d\Lambda_L(i,x)=w_i u_i(x)d\mu(x) .
$$
则 $u_i>0$ 几乎处处，$0\le p_i\le1$，并且
$$
 \boxed{\begin{aligned}
      D={}&\int\{S_i(1-S_i)+(S_i-p_i)^2\}\,d\Lambda_L(i,x)\\
           &+\mathbb E\sum_i u_i^2|\nabla p_i|^2
                 +\tfrac12\mathbb E\sum_{i\ne j}
                        c_{ij} u_i u_j(p_i-p_j)^2 .
 \end{aligned}}                                                     \tag{6}
$$
这里的 $D$ 与 (3) 相同。$\Lambda_L$ 用 $M_{ji}=u_i^{x_j}$ 代替原核，仍满足 (1)、(3)，因为
$$
           \operatorname{Cov}(P,Q)=
                            \mathbb E\sum_i u_i^P\partial_iQ.
$$
(4) 的右侧也仍可用，在与 $S'$ 相乘前用 $\int (p_i-S_i)d\Lambda_L=0$ 减去常数 $1/2$ 即可。

### 梯度方程与正性

记 $v_i$ 在自己的第 $i$ 坐标两端取零迹，在其余方向不要求边界值。对各分量属于一阶 Sobolev 空间的向量场定义
$$
    B(v,z)=\mathbb E\sum_i\nabla v_i\cdot\nabla z_i
                              -\mathbb E\sum_{i,j}c_{ij}v_i z_j .
$$
有
$$
  \begin{aligned}
    B(v,v)&=\mathbb E(\operatorname{div}v+v\cdot\nabla V)^2
           +\frac12\mathbb E\sum_{i,j}
                         |\partial_i v_j-\partial_j v_i|^2,\\
    B(u^P,v)&=\mathbb E\sum_i v_i\partial_iP .                      \tag{7}
  \end{aligned}
$$
第一式在矩形上逐坐标分部，边界处 $v_i$ 及其切向导数为零。可先对第 $i$ 分量在第 $i$ 方向用正弦、其它方向用余弦的有限级数证明，再由一阶稠密性取限。左端为零时，后一项给出 $v$ 是梯度。例如在上述级数的每个频率上，分量向量与频率平行，故有一阶势函数。首项及边界再使该势为常数，故 $v=0$。

固定图与截断后，密度有正上下界，普通 Poincaré 不等式给出逆算子的弱解。其二阶弱导数属于二阶可积空间，因移项后是 Neumann Laplace 方程，右端二阶可积，逐项用余弦级数即可。故 $u^P$ 的分量有规定的迹。第一式极化并代入这一梯度，一次分部后即为第二式。

若 $P$ 递增，则按分量分开 $u^P$ 的正部和负部，记为 $v^+,v^-\ge0$。$B(v^+,v^-)\le0$，因为梯度交项和对角项为零，非对角项由 $c_{ij}\ge0$。以 $v^-$ 测 (7)，得 $B(v^-,v^-)=0$。故 $u^P\ge0$。对 $H$，在单分量弱方程中可用
$$
        (-L+C)u_i\ge w_i
$$
其中 $C\ge1+\max_j\|c_{jj}\|_\infty$。以充分小的正常数倍 $(x_i-\epsilon)(1-\epsilon-x_i)$ 为下解即可知 $u_i$ 在任一内紧集有正下界。

### 商的能量

因 $0\le u_i^F\le u_i$，向量 $z_i=(u_i^F)^2/u_i$ 仍是 (7) 的合法测试。在 $0\le a\le b$ 上，$a^2/b$ 延拓到原点为零后是 Lipschitz 函数，故有一阶弱导数及规定的零迹。现在对
$$
                  B(u^F,u^F)-B(u,z)
$$
展开两种表达。对梯度项逐分量用
$$
      |\nabla (u_i p_i)|^2-\nabla u_i\cdot\nabla(u_i p_i^2)
                              =u_i^2|\nabla p_i|^2.
$$
零阶的对角项完全消去，对称化余项即给 (6) 第二行。按 (7)，同一差为 $\int (S_i p_i-p_i^2)\,d\Lambda_L$。再由 $D=\int S_i(1-p_i)\,d\Lambda_L$ 即得 (6)。

在有限球面图的两块振幅先验下，角配分在每个平方半径上均光滑，因对每点的角取平均后奇次方消失。连续性与正性给闭盒上的正下界。只取一部分格点时，先把其它点的振幅按 Beta 先验积分，所得仍有此性质。截断后密度仍有格条件。凡在原有限图上 $D$ 小、$\operatorname{Var}H$ 有界的光滑分拆，均可先为该图选充分小的 $\epsilon$ 在 (6) 保留所需精度。不要求 $u_i$ 的点态界在 $\epsilon\downarrow0$ 时一致。

## 两种位置权的限制

零场原图取 $x_i=|P_A s_i|^2$，两块各至多二维。按[全局旋转](aggregate.md#一次旋转后用梯度)，
$$
        K_{ji}(x)=\frac2N\sum_{a\in A,b\in B}
                 \mathbb E[s_i^a s_i^b s_j^a s_j^b\mid x]
$$
也满足 (1)，且逐项非负。这里不截断，并可先只给所需坐标的振幅，再用全体振幅下的条件独立和正二点。两种核满足
$$
      \mathbb E\sum_i (M_{ji}-K_{ji})\partial_iP=0
                    \qquad\text{对每个 }j .
$$
这只检验梯度。不能把 $S_i(1-S_i)$ 自动当作另一份梯度。如果 $F$ 的 Hessian 非负，单个 $S_j$ 递增，可以对它单独用此式，得到对 Hessian 的带权等式。用以上方法还未能把 (3) 的交叉方差下界传给 $K$。

## 逐点分位也有一份热相关费用

最前面的逐点分位可以在 (6) 中直接使用，梯度费用只留各坐标自己的一项。准确地说，定义
$$
 u_i^P(\Psi(U))=\sum_{k\le i}J_{ik}(U)
                   \int_{0<u<U_k<v<1}\overline{\Delta_k P}\,du\,dv .
$$
这里 $u_i^P$ **只依赖 $x_1,\ldots,x_i$**，因为后缀已平均且 $\Psi_i$ 只用此前的均匀数。由 (2) 有
$$
        -\operatorname{div}_\mu u^P=P-\mathbb E P,\qquad
        \operatorname{div}_\mu v=\operatorname{div}v+v\cdot\nabla V .
$$
令 $u_i=u_i^H$、$p_i=u_i^F/u_i$，则 $0\le p_i\le1$，并有
$$
 \boxed{\begin{aligned}
      D={}&\int\{S_i(1-S_i)+(S_i-p_i)^2\}\,d\Lambda(i,x)\\
           &+\mathbb E\sum_i u_i^2|\partial_i p_i|^2
                 +\tfrac12\mathbb E\sum_{i\ne j}
                        c_{ij} u_i u_j(p_i-p_j)^2 .
 \end{aligned}}                                                     \tag{8}
$$
在正光滑密度情形直接证明，Beta 密度也可在前述截断中使用，或如下直接保留端点权。

事实上对这样的三角向量场 $v,z$，逐坐标分部给出
$$
 \begin{aligned}
    \mathbb E\operatorname{div}_\mu v\,\operatorname{div}_\mu z
             &=\mathbb E\sum_{i,j}
                        (\partial_i v_j)(\partial_j z_i)
                     -\mathbb E\sum_{i,j}c_{ij}v_i z_j\\
             &=\mathbb E\sum_i(\partial_i v_i)(\partial_i z_i)
                     -\mathbb E\sum_{i,j}c_{ij}v_i z_j .
 \end{aligned}
$$
对三角矩阵的最后一步，$i\ne j$ 时两枚导数中至少一个为零。用 $v=z=u^F$ 的式子减去 $v=u^H,z_i=u_i p_i^2$ 的式子，与 (6) 的商能量计算相同，即得 (8)。

说明端点处理。设第 $k$ 坐标的条件分布函数与密度为 $B_k(t\mid x_{<k}),b_k(t\mid x_{<k})$。$b_k$ 为相应 Beta 密度乘正光滑因子，该因子在固定图上一致上下有界。分位对位置 $x_l$、$l<k$ 的导数
$$
                 -\partial_{x_l} B_k(t\mid x_{<k})/b_k(t\mid x_{<k})
$$
在 $t=0,1$ 两端均为 $t(1-t)$ 乘有界光滑函数。确实靠近零处在积分中令积分变量等于 $t$ 乘单位区间变量，靠近一处改用尾积分即可。自己的均匀数导数是 $1/b_k$，而
$$
  \int_{0<u<B_k(t)<v<1}\overline{\Delta_k P}\,du\,dv
       =\int_0^t\Big(\mathbb E[P\mid x_{<k}]
                 -\mathbb E[P\mid x_{<k},x_k=s]\Big)b_k(s)\,ds .
$$
此项除以 $b_k(t)$ 同样为 $t(1-t)$ 乘光滑函数。依次用链式法则，得 $u_i^P=x_i(1-x_i)$ 乘光滑函数。$P=H$ 时仅 $k=i$ 一项已给出正下界乘 $x_i(1-x_i)$，因条件均值关于 $x_i$ 的斜率至少是 $w_i$，而 Beta 密度前的因子有正下界。故 $p_i$ 也可按光滑函数处理。各边界积分均有相应零因子，且 $c_{ii}$ 在端点的二阶极点被两份零因子抵消。这就给出直接分部的依据。

若只取部分坐标，其边缘对数密度的混偏导还满足
$$
     c^{\rm 边缘}_{ij}(x_I)
        =\mathbb E[c_{ij}\mid x_I]
              +\operatorname{Cov}(\partial_i V,\partial_j V\mid x_I)
        \ \ge\ \mathbb E[c_{ij}\mid x_I]\qquad(i\ne j\in I).
$$
这是微分积分公式，两个得分在被积分坐标中都递增。特别在球面的两块振幅表上，原图的 $c_{ij}$ 包含两张条件角图上邻接 $i,j$ 的边作用的协方差。具体每个块用其自身的平方半径 $r_i$ 及单位方向 $\omega_i$，一阶量是
$$
       E_i=\frac1{2r_i}\sum_{k\sim i}
                     J_{ik}\sqrt{r_i r_k}\,\omega_i\cdot\omega_k .
$$
这里 $J_{ik}$ 另指原边耦合。由[混合偏导](../arrival/dilute.md#一条真边)的同一分解，每块贡献条件 $\operatorname{Cov}(E_i,E_j)$，另有 $i,j$ 直接相邻的非负项。故 (8) 的末项也控制这些真实边读数的条件协方差，可逐块单独保留。
