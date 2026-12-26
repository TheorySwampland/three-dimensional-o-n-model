# 周期盒上一条横向桥在小窗内的真实访问

**原格定理，研究推导待复核。** 取三维最近邻铁磁 XY 的自由磁化率端点 $\beta_\chi$。周期长方体三边在 $[n,2n]$，纵场 $0\le h\le n^{-1}$。写 $X_i=\cos\theta_i$、$Y_i=\sin\theta_i$、$z_i=X_i+\mathrm iY_i$、$K(i,j)=\langle Y_iY_j\rangle_h$。用[指定两条腿](../arm/pairing.md#一枚访问点)的正权
$$
   B_x(y,z)=W(xy\mid xz)
           =\tfrac12\int(1-p_x^2)\,d\mu_{yz,h}(p),
$$
其中 $p$ 是抽取 $y,z$ 之间实际横向路后的逐点余振幅，桥的总质量为 $K(y,z)$。下面不使用全格距磁场极限，也不要求齐次场的二阶矩长度估计。

给定任意充分小的 $\lambda>0$。有固定 $c,\delta>0$ 及一个增长纪录半径 $n^{c\lambda}\le s\le n^\lambda$，使下列各式成立。常数可依赖 $\lambda$。记全格自由零场点积 $G$ 及其盒单位
$$
            a_s=s^{-3}\sum_{|v|_\infty\le s} G(v).
$$
对任一中心 $z$ 和壳 $D_z=\{x:s\le |x-z|_\infty\le 2s\}$ 有
$$
 \boxed{\begin{aligned}
       K(x,z)&\asymp a_s &&(x\in D_z),\\
       \frac1{|D_z|}\sum_{x\in D_z} B_x(y,z)
           &\le C a_s n^{-\delta} K(y,z)^{1-1/p} &&(\text{任意 } y).
 \end{aligned}}                                                       \tag{1}
$$
第二式对任意固定充分大的偶数 $p$ 成立，$\delta$ 不必随 $p$ 减小，$C$ 可依赖 $p$。尤其可在选好 $\delta$ 后令 $p$ 大到足以支付任意指定的多项式个数的求和损失。

## 小窗与真实边界

先取 $s$ 满足[每个前缀中的增长纪录 (3)](../drift/record.md#全部前缀)，上限取 $n^\lambda$。保留
$$
  X_l/X_s\le(l/s)^{3/2+\epsilon},\quad
  X_l=\sum_{|v|_\infty\le l}G(v),\qquad 1\le l\le s
$$
及 $s\ge n^{c\lambda}$，减小 $c$ 吸收取整。由[普通纪录的固定倍率比较](../drift/cone.md#小锥和两端)，$G(v)\asymp a_s$ 在这个壳上成立。具体地，小固定倍率内盒的和至多为 $X_s/2$，故壳上有一个轴向半径 $c_1s$ 的值至少为 $c_2 a_s$。更小半径 $c_1s/2$ 处由单调性有上界 $C a_s$。沿轴向对数凸延长到 $6s$，再用面对角反射即可。由 $X_s\gtrsim s$ 还有 $a_s\gtrsim s^{-2}$。

切出以 $z$ 为中心、半径 $\lfloor n/8\rfloor$ 的不自交自由立方体。把外邻自旋都固定为零角，内部保留齐次场。距中心不超过 $2s$ 的每点磁化 $\le C n^{-\kappa}$，$\kappa>0$ 固定。事实上由[场次加](../../lee/response.md#正场与分离源)至多为全格齐次场磁化 $M(h)$ 加上较小盒的全正边界磁化 $W_{\lfloor n/16\rfloor}$，两者的幂界见[正场和单臂](../intersect/stiff.md#两个方向的转换)。以下总取 $\lambda$ 充分小，特别 $\lambda<1/4$。

在环面上给定外部，用[任意外角比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，每个内部复荷矩的模都至多是该全正盒中的对应矩。其一荷中性二点由[未接场的标签 (2)](../amplitude/source.md#把二荷窗的矩带入正场)至多为自由盒零场点积加 $C n^{-2\kappa}$。对全格零场同样条件化，故自由盒零场点积至少为 $G(x-z)- C n^{-2\kappa}$。回到环面，Ginibre 增边增场给相同的下界。同号普通二点按同一个 (2) 至多为 $C n^{-2\kappa}$。二者相减为 $2K(x,z)$，故得到 (1) 首行。

取 $f$ 为壳上的均匀概率，$F=\sum_x f_x z_x^2$。对偶数 $p$，$|F|^p$ 的复荷展开各系数非负，同样可用全正盒。由[小窗矩的传递 (3)](../amplitude/source.md#把二荷窗的矩带入正场)和[二荷窗的矩 (5)](../amplitude/cycle.md#三维临界尺度)，
$$
         \|F\|_{p,h}\le C p\,s^{-\epsilon_0} a_s+C n^{-\kappa}.
                                                                    \tag{2}
$$
后一个引用取半径 $2s$，因 $X_{2s}\ge X_s$，增长纪录条件至多改变固定常数。只在自由子图计算其零场上界。于是可使 (2) 至多为 $C_p n^{-\delta} a_s$，$\delta>0$ 独立于固定阶数。

## 指定一条有场的横向路

保留场腿端口的实配对。$d_x$ 为总接合数，$l_x$ 为所选 $y,z$ 桥的接合数。令 $P_x=l_x/(2+2d_x)$，$P=\sum f_x P_x$。有
$$
       B_x(y,z)=\int P_x\,d\mu_{yz,h},\qquad
       \int P^p\,d\mu_{yz,h}\le C_p(s^{-3p}+\langle |F|^p\rangle_h).
                                                                    \tag{3}
$$
首式用[真实访问 (3)](../arm/pairing.md#一枚访问点)及给定配对时相应接合占去平方振幅的条件均值。为说明第二式，先去掉 $y,z$ 两点，舍去的量至多 $C s^{-3}$。当剩余均值超过 $2p^2\max f_x$ 时，按 $f_xP_x$ 归一独立抽 $p$ 次，互异概率至少一半。故只需保留互异且避开端口的项。

在每个被选点切开一对指定接合，从第一枚 $Y$ 端口开始交替换成 $X$ 和 $Y$，$p$ 偶时另一枚端口仍为 $Y$。每处给出一个新的 $X_xY_x$ 插入和系数 $1/(2+2d_x)$。未选中的场路仍须接在第一色，所有项非负。像中只需把每个切口接回就能恢复原来的桥和各处选择。这是[单链换色 (4)](../../large-charge/orderhit.md#单链的次序恒等式)在真实纵场的直接版本，对 $y=z$ 亦将两端按标签区分。放开互异和配偶限制后，积分上界为固定倍的
$$
     \left\langle Y_yY_z\left(\sum_x f_x X_xY_x\right)^p\right\rangle_h
       \le 2^{-p}\langle |F|^p\rangle_h ,
$$
因为单项式期望非负，且 $2\sum f_x X_xY_x=\Im F$。这证明 (3)。由 $s^{-3}\lesssim a_s/s$，缩小 $\delta$ 后，(2)、(3) 及桥质量上的 Hölder 给出 (1) 第二行。

相较于直接在环面用 $B_x(y,z)\le K(x,y)K(x,z)$，这里以起点周围的一只小壳换得严格的半径幂。保留原来的横向桥质量后，可以在[两个远端之间](remote.md)求和。
