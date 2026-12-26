# 普通桥起点段与全外后段的幂次独立

**研究推导，待复核。** 三维临界零场自由 XY。取[同号点裂](scale.md)的 $R=2^j,\ j\in\mathcal E,\ T(p)\ge cR$，$c>0$ 固定，置 $m=\lfloor cR/4\rfloor$。在普通桥 $0\to p$ 中保留全部实际时间标记。记

* $P$ 为从零出发到首次到达 $\partial Q_h$ 的前缀，$1\le h<m$，
* $Q$ 为从 $p$ 反读到首次到达 $\partial Q_m$ 的前缀。

均不读最后一次到达的停留。后者保留原桥最后离开 $Q_{m-1}$ 后直到 $p$ 的步列，可以离零任意远。记联合概率为 $J$，边缘为 $J_P,J_Q$。则存在 $\eta>0$ 使
$$
      \boxed{\qquad
        \|J-J_P\otimes J_Q\|_{\rm TV}
                 +\mathbb E_J[1-1/\rho]
                     \lesssim_c (h/R)^\eta .
      \qquad}                                                       \tag{1}
$$
$\rho\ge1$ 为两段的真空配分相互作用，定义见下。$J_P$ 可换成无限臂的同样前缀，由[单臂换端](exchange.md)。于是若 $|p|\asymp R$，反读端也只留半径 $h$ 的前缀，两边都可以独立无限臂替代，改进了[两端段的壳比较](both.md)。在 $\mathcal E_*$ 上可取任意 $|p|\ge R$。这里没有把外段以外的较早访问 $\mathbb Z^3\setminus Q_m$ 也披露出来。

## 取两枚辅助点

只需 $\lambda=h/R$ 足够小。令
$$
   k=\lfloor R\lambda^{1/4}\rfloor,\quad
   l=\lfloor R\lambda^{2\tau}\rfloor,\quad
   L=\lfloor R\lambda^\tau\rfloor,\qquad a=ke_1,\quad b=le_1 ,
$$
其中 $\tau>0$ 足够小。由[滑动红外](../../infrared/scale.md)及[纪录的过去 (1)](scale.md)，
$$
      X_L\gtrsim\lambda^{2\tau} X_R,\qquad
      X_l\lesssim\lambda^{2\tau(1+\alpha)} X_R.
$$
以 $G(b)$ 上界两盒差中的二点，得
$$
              G(b)\gtrsim a_R\lambda^{-\tau}.                       \tag{2}
$$
对任意同时削弱 $Q_h$ 和 $\{|x|\ge m\}$ 内点振幅的图，记其二点为 $B$，有
$$
      B(a,b)=G(b)[1+O(\lambda^\tau)] .                              \tag{3}
$$
事实上在原格保留避开两处削弱的步列，余图上这些步列只会增重。走到 $\partial Q_m$ 的质量至多为 $C a_R$，由[镜向触面上界](../drift/image.md#不损失的方向)对六面相加。访问 $Q_h$ 的质量由[小盒命中](../../non-gaussianity/transport/box.md)至多
$$
            C(h/k) a_k\lesssim a_R \lambda^{1/4}.
$$
又由[分离差分](../../ward/flux/chart.md#结论)，
$|G(b-a)-G(b)|\lesssim(k/l)a_l\lesssim a_R\lambda^{1/4-6\tau}$。合用 Ginibre 和 (2) 即得 (3)，可取 $\tau<1/48$。

还需要
$$
       C(0+a-b-p)\lesssim \lambda^\eta G(b)G(p).                    \tag{4}
$$
这次 $b$ 未必有 $R$ 量级的有效半径。沿用[同号点裂 (3)](scale.md#在一个二荷纪录处接链)的证明，以 $p$ 作锚，故三角式的分母只用 $G(p-v)$，$v\in Q_k$。单段的两端条件也只在 $p$ 检查。对任一这样的 $v$ 有
$$
 \begin{aligned}
      H_{bp}(v)
         &\le G(p-v)P_\infty(b-v)+P_\infty(p-v)G(b-v)\\
         &\lesssim G(p)[B_l+a_l/\Theta_R]
          \lesssim G(p)G(b)\lambda^{-6\tau}/\Theta_R .
 \end{aligned}
$$
$P_\infty$ 为单臂的一访，$B_l$ 为二荷包络。第一项用[一访包络](../../embedding/association/residence-power.md#结论)，第二项用[定向一访](../virial/ratio.md#定向两端)，末步用 $B_l\lesssim (R/l)^\rho B_R$ 及 $B_R\asymp a_R/\Theta_R$。这就是所引证明中同点费用多乘 $\lambda^{-6\tau}$，故若原幂为 $\eta_0$，接链后得 $\lambda^{\eta_0/4-6\tau}$。固定 $\tau<\eta_0/48$，下文取 $\eta\le\tau$ 即可。

## 在配分比大的一侧保留它

记 $z,w$ 为两段的末点，$d\alpha,d\beta$ 为其未归一传递权。记 $G^P,G^Q$ 为各自余二点，$B,F$ 为两段都读后的余二点、余荷矩，包含外腿振幅。由[同时切开 (2)](both.md#两次切开)，
$$
  dJ=\rho B(z,w)d\alpha d\beta/G(p),\qquad
         \rho=\frac{Z^{P,Q}Z}{Z^P Z^Q}\ge1 .                         \tag{5}
$$
配分比对固定有限步列按自由极限理解。[差方向交换](../../large-charge/dipole.md#输入和交换)给
$$
    B(z,w)B(a,b)\le B(z,b)B(a,w)+F(z+a-b-w).
$$
乘 $\rho$ 及两段传递权后，
$$
         \iint \rho F(z+a-b-w)d\alpha d\beta
                              \le C(0+a-b-p).                      \tag{6}
$$
在原四点中从正腿 $0$ 正向读 $P$、负腿 $p$ 反向读 $Q$。若两者相配，所读部分仍分离，若各自与一枚辅助腿相配，也都能读到相应的面。两段同读时附加配分比恰为 $\rho$，由[实际时间密度](../../non-gaussianity/competition/stop.md#连续时间与改换终点)对两侧分别切开。余下两种配对都在 $F$ 内，故可在有限图积分，再在固定位置对自由极限用 Fatou。

固定 $Q$，令 $U=\rho B(z,b),\ V=G^P(z,b)$。则
$$
       \int |U-V|\,d\alpha+\int(\rho-1)B(z,b)\,d\alpha
                                     \lesssim a_R.                   \tag{7}
$$
确实 $U\,d\alpha$ 正是先在 $Q$ 留下的图上从零读至 $\partial Q_h$、终点为 $b$ 的前缀质量，总质量 $G^Q(0,b)\le G(b)$。$V\,d\alpha$ 为原格对应质量。更直接地，$B(z,b)\le V$，且
$$
       \int[V-B(z,b)]d\alpha
         \le \mu_{0b}\{\gamma\text{ 到达 }\partial Q_m\}
         \lesssim a_R ,
$$
因为在 $P$ 的余图中忽略走到 $\partial Q_m$ 的步列，其余步列再施加 $Q$ 的削弱不会降权，见[同时切开 (3)](both.md#两次切开)。结合 $\int U\le\int V$ 和 $U\ge B(z,b)$ 得 (7)。

另一项只用
$$
            B(a,w)\le G^Q(a,w)=:W,\qquad
                    \int Wd\beta=G(p-a).
$$
因此对任一事件 $E$，由 (3)–(7) 及 $G(p-a)/G(p)=1+O(\lambda^{1/4})$，
$$
  J(E)\le \iint_E\frac{Vd\alpha}{G(b)}
                    \frac{Wd\beta}{G(p-a)}+O(\lambda^\eta).
$$
右端主项是两个概率的乘积，所以两边总变差也在同一量级。分别取边缘，再作三角不等式，即得 (1) 第一项。

在 (5) 中改乘 $1-1/\rho$，同一交换的主项由 (7) 第二项控制，误差仍用 (6)，即得 (1) 第二项。还可在质量上保留刚才被放大的差，得到
$$
       \iint \frac{\rho B(z,b)\,[G^Q(a,w)-B(a,w)]}
                       {G(b)G(p)}d\alpha d\beta
                                      \lesssim\lambda^\eta .
$$
事实上将 $B(a,w)$ 放大到 $W$ 后的上界，整空间积分至多为 $1+O(\lambda^\eta)$。这控制了内前缀留下的真实削弱对从外面返回的另一枚磁腿的平均影响，没有估计这条路实际触及整个 $Q_h$ 的概率。
