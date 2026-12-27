# 不变事件上的子球概率算子与标量 Casimir

**研究推导，待复核。** 三维临界最近邻自由 XY 的固定伸缩不动磁聚点，取非平凡物理荷，假设最低径向能量为三。用[不变事件 (1)](orbit.md#结论)的 $\rho,u,\mathsf G,\mathsf K,\mathcal I,\sigma$，全部算子均在除以 $W$ 的图里读取。特别 $\sigma=(u\,d\rho)|_\mathcal I$ 是概率，$u$ 是正单位底态。关于算子的结论不要求有正调和余量。末节才加入这种假设，给出排除它的一条充分条件。没有证明该条件。

## 概率算子

对 $0<s<1$ 取
$$
 \begin{aligned}
    A_s&=\int s^D1\,d\rho,\qquad
    \langle f,\Pi_s k\rangle_\sigma
          =A_s^{-1}\langle f,s^D k\rangle_\rho ,
                              \qquad f,k\in L^2(\sigma),\\
    d\nu_s(l)&=\frac{\sqrt{(1-l)(1-s^2l)}}{Z_s}\,dl,
               \qquad 0<l<1,\qquad \nu_s(0,1)=1 .
 \end{aligned}
$$
测试在 $\rho$ 图上作不变函数使用。右侧双线性式先对有界非负函数使用，再分解及延拓。$\Pi_s$ 保正、保常数、自伴、半正定且紧。$s\uparrow1$ 时算子范数收敛到仍有这些性质的 $\Pi_1$。

以 $\eta_j$ 表该物理荷**全部旋转标量初级**的一份正交单位基，能量 $\ell_j=3+\beta_j$，$\beta_j\ge0$。则
$$
           T\eta_j=\int_{\mathsf G} U_g\eta_j\,dg
$$
给出 $L^2(\sigma)$ 的正交基，未归一。此处 $dg$ 沿用[整群归一 (3)](orbit.md#在不变事件上计算密度)，$Tu=1$。具体有
$$
 \boxed{\begin{aligned}
    \|T\eta_j\|_{L^2(\sigma)}^2
          &=\frac1\kappa\int_{B}(1-|z|^2)^{\beta_j}\,d^3 z,\\
    \Pi_s T\eta_j
          &=\left(\int_0^1(sl)^{\beta_j}d\nu_s(l)\right)T\eta_j,
                                  \qquad 0<s\le1 .
 \end{aligned}}                                                       \tag{1}
$$
这里 $\nu_1(dl)=2(1-l)\,dl$。故取自伴算子
$$
             \mathcal C=2(\Pi_1^{-1}-1)
$$
时，其本征值是 $\beta_j(\beta_j+3)=\ell_j(\ell_j-3)$，即三维标量共形 Casimir。在本页里逆仅在天然稠密域上定义。

另外若有[可积的热调和函数](../pairball/affine.md#结论)，记 $m_a=T p_a$ 为[全群平均 (4)](orbit.md#在不变事件上计算密度)。则
$$
      \boxed{\qquad
        \Pi_s m_a=\int_0^1 m_{a s l}\,d\nu_s(l),
                          \qquad 0<s\le1 .
          \qquad}                                                    \tag{2}
$$
这是 $L^1(\sigma)$ 的等式，$m_a$ 无需二阶。

## 延拓和紧性

对任一非负 $f$，$Tf=\int_\mathsf G U_g f\,dg$ 不变。对有界不变 $b\ge0$ 有
$$
                  \int b\,Tf\,d\sigma=\int b f\,d\rho               \tag{3}
$$
因为 $\int_\mathsf G U_g u\,dg=1$。若 $f$ 一阶可积，$T$ 也可按此式对有号函数使用。记 $u_z=e^{z\cdot P}u$。由[子球权 (3)](../fixed/weight.md#任意子球及推进)，
$$
          s^D1=\frac1\kappa\int_{|z|<s}u_z\,d^3z,\qquad
                  Tu_z=(1-|z|^2)^{-3}.
$$
第二式因为 $u_z$ 是 $(1-|z|^2)^{-3}$ 乘 $u$ 的一份保球平移。于是
$$
        A_s=T(s^D1)=\frac1\kappa\int_{|z|<s}(1-|z|^2)^{-3}\,d^3z .
$$
故上面的定义给出保正、保常数和对称性，同时以 $A_s$ 为原双线性式的二阶范数上界。具体地可先在有限分割的指标上构成正矩阵，用边缘和 Cauchy。由 (3) 还有
$$
                \Pi_s k=A_s^{-1} T(s^D k).
$$
对 $k\in L^1(\sigma)$，$s^D|k|$ 在 $\rho$ 下积分为 $A_s\|k\|_1$，故这条式子确有意义。

算子 $k\mapsto s^{D/2}k$ 从 $L^2(\sigma)$ 到 $L^2(\rho)$ 范数至多 $\sqrt{A_s}$，取半步配对即得。非负有界输入可用二阶有限的递增截断和保正性验证，之后再稠密延拓。故 $\Pi_s$ 半正定。把 $s^{D/2}k$ 写成 $s^{D/4}$ 作用到 $s^{D/4}k$，前者在 $L^2(\rho)$ 紧，见[完整物理带](../copy/purity.md#结论)，得 $\Pi_s$ 紧。

## 有限带向量的群平均

对径向能量不超过 $L$ 的 $\eta$，有 $\eta\in L^1(\rho)$，见[各荷一阶界 (4)](../fixed/weight.md#各荷共用的一阶上界)。其实
$$
          \|T|\eta|\|_{L^2(\sigma)}
                      \le s^{-L}\sqrt{A_{s^2}}\|\eta\|_2 .          \tag{4}
$$
因为 $|\eta|\le s^D|s^{-D}\eta|$，在 (3) 的右侧把热步移到 $b$，再用上段的二阶界。这还保证两根有限带向量 $\eta,\omega$ 的配对可绝对换序，
$$
      \langle T\eta,T\omega\rangle_\sigma
                   =\int_{\mathsf G}\langle\eta,U_g\omega\rangle_\rho\,dg .
                                                                    \tag{5}
$$
对两边先用 $|\eta|,|\omega|$ 即可。

对任一旋转标量初级 $\eta_j$，有
$$
          U_g\eta_j=(1-|g0|^2)^{\ell_j}e^{(g0)\cdot P}\eta_j .
$$
用[保球变换 (2)](../fixed/weight.md#积分与保测变换)的李代数证明。该步只用初级、标量及带界，不用向量保正。于是 (5) 给出正交性和 (1) 首行。确实 $e^{z\cdot P}$ 的正次项都与初级正交。

为证完备性，给任一有限带 $\eta$ 有
$$
                T(P_i\eta)=T(K_i\eta),\qquad K_i=P_i^* .
$$
因为 $P_i-K_i$ 是[保球一参数群的生成元](../pulserow/escape.md#群作用)，而 $T U_g=T$。求导时，在能量上限 $L+n$ 上 (4) 取 $s=\exp(-1/(1+L+n))$ 给 $O(1+L+n)$ 的界。由[生成元带界 (2)](../copy/cylinder.md#生成元)，指数幂级数在零附近于二阶和一阶均绝对收敛，故可逐项取群平均并求导。对旋转非标量初级先作 $\mathsf K$ 平均即被消去。任何能层都是初级与来自低一层的升算子像之和，这是正交补恰为各降算子共同核。故逐层归纳，全部有限带的群平均都在上述标量初级像的线性包内。

若 $f\in L^2(\sigma)$ 同这些像正交，$s^D f\in L^2(\rho)$ 即同全体有限带正交，由 (3)–(4) 和自伴性可得。故 $s^D f=0$。令 $s\uparrow1$，$s^D$ 在 $L^1(u\,d\rho)$ 中强趋恒等，因 $s^D u=s^3u$ 给一阶收缩，同时在该空间中可用 $L^2(\rho)$ 中的元素逼近，而二阶收敛蕴含此一阶收敛。故 $f=0$。

## 计算一次压缩

沿用[全群平均的热步 (5)](orbit.md#一次远距离热步怎样搬动全群平均)的分解 $g^{-1}(sw)=z'+r k(w)$，$k\in\mathsf G$。当 $z=g^{-1}0$，有
$$
                      r=\frac{s(1-|z|^2)}{1-s^2|z|^2}.
$$
这是以 $z$ 为双曲中心、相应同心半径为 $s$ 的球的欧氏半径。可把 $z$ 旋至第一轴，用轴上两个端点 $(|z|\pm s)/(1\pm s|z|)$ 相减除以二得到。

每个标量初级都有 $J_{z',r}^*\eta_j=r^{\ell_j}\eta_j$。确实用[仿射有限带式](../pairball/affine.md#平移的有限公式)把 $J_{z',r}$ 作用于任一有限带测试，正次数升算子项均与 $\eta_j$ 正交。因而
$$
 \begin{aligned}
       s^D U_g\eta_j&=r^{\ell_j}U_{k^{-1}}\eta_j,\\
        s^D U_g p_a&=r^3 U_{k^{-1}}p_{a r}.
 \end{aligned}
$$
第二式只在有调和输入时使用。两式先对 $g$ 积分，再作 $T$，后者消去 $U_{k^{-1}}$。第一式所需绝对换序由
$\int s^D(T|\eta_j|)\,d\rho=A_s\int T|\eta_j|\,d\sigma$ 给出。第二式直接由非负换序。故 $\Pi_s T\eta_j$ 是 $T\eta_j$ 乘 $A_s^{-1}\int r^{\ell_j}\,dg$，且 $\Pi_s m_a=A_s^{-1}\int r^3 m_{ar}\,dg$。

写 $l=r/s$，则 $|z|^2=(1-l)/(1-s^2l)$。球坐标换元给
$$
              r^3\,dg\ \longmapsto\,
      \frac{3s^3}{2(1-s^2)^2}\sqrt{(1-l)(1-s^2l)}\,dl .
$$
由 $j$ 取底层知其质量就是 $A_s$。这证明 $s<1$ 的 (1)–(2)。

当 $s\uparrow1$，本征值逐项收敛，因 $d\nu_s/dl\le2$，全部 $\beta_j\ge B$ 的本征值至多 $2/(1+B)$。底能以下无项，每个有界带有限维，故是算子范数收敛。特别 $\Pi_1$ 保留保正、保常数和紧性。由二阶稠密和一阶收缩得到 $L^1(\sigma)$ 的逐向量收敛。再用 $p_a$ 的一阶连续性和 (3) 得到 (2) 的端点版本。

## 一条充分的热步条件

若对所有 $\tau>0$，
$$
          \boxed{\qquad e^{-\tau\mathcal C}
                          \ \text{保持非负函数}\qquad}               \tag{6}
$$
则不存在非零、非负、平移不变、热调和且有有限正底矩的 $h$。只须对一列趋零的 $\tau$ 得 (6)，其余由复合和强连续性给出。

假定 (6)。因常数是零特征函数，便有 $L^1(\sigma)$ 上的保正强连续收缩半群，二阶稠密给强连续。以下用 $\mathcal C_1$ 表其生成元的相反数。由在二阶上的等式和一阶收缩，有
$$
     \Pi_1=2(2+\mathcal C_1)^{-1}
             =\int_0^\infty 2 e^{-2y} e^{-y\mathcal C_1}\,dy .
$$
若还有 $h$，则对 $t\mapsto m_{e^t}$ 作任意光滑紧支概率核卷积，得到 $L^1(\sigma)$ 值函数 $M(t)$。其一阶范数为一，每一阶导数范数一致有界。由 (2) 的端点和 $l=e^{-y}$，
$$
        \Pi_1 M(t)=\int_0^\infty
                            2(e^{-y}-e^{-2y})M(t-y)\,dy .
$$
右侧卷积在实线上由 $\tfrac12(\partial_t+1)(\partial_t+2)$ 还原。故 $M(t)$ 在 $\mathcal C_1$ 的域内，有
$$
                      \mathcal C_1 M=M''+3M'.
$$
对右边的实变量算子取热步
$$
      R_\tau M(t)=E\big[M(t+3\tau+\sqrt{2\tau}\,Z)\big],\qquad
                               Z\sim N(0,1).
$$
则 $e^{-\tau\mathcal C_1}R_\tau M(t)$ 对 $\tau>0$ 的导数为零，因为两项相消。各处可在一阶中求导，高斯积分可按图范数作出，因为 $M$ 本身及 $\mathcal C_1 M$ 一致有界且连续。送 $\tau\downarrow0$ 取值得
$$
          M(t)=e^{-\tau\mathcal C_1}R_\tau M(t).
$$
对 $t$ 微分，按高斯密度导数的一阶范数，得 $\sup_t\|M'(t)\|_1\le C/\sqrt\tau$。令 $\tau\to\infty$，知 $M$ 恒定。再取近恒等卷积，故 $m_a$ 不依赖 $a$。它是概率密度，违背[不变事件上的逃逸 (1)](orbit.md#结论)。

同一论证实际只需 $e^{-\tau\mathcal C}$ 在一阶上有强连续延拓且范数为 $o(\sqrt\tau)$。本页由真实保正输入得到的是整个 $\Pi_s$ 族，尤其包括固定一次预解式 $\Pi_1$ 的保正性。尚未由此推出 (6) 或上述一阶范数增长条件。
