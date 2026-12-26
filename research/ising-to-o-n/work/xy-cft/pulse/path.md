# 从场端到场端的实色开路有二阶总时间界

**原格推导，待复核。** 三维最近邻自由 XY 在磁化率端点，假设[非零全格距磁极限 W](../normalization.md)。齐次正场 $h$，取 $m=M(h)\asymp a_s,\ m\le\epsilon_0 a_s$，$U=\langle z_0^2\rangle_h\asymp b_s$，$q=hms^3\le 1$。记 $\lambda=hm$，$T_*=U/\lambda$。这里读[一份物理图的真实横向路](../conductance/duration.md)，不读两份图折叠后的开迹。$\mu_{hh}$ 的两端都按实际场强取和，$T_y$ 是该路在 $y$ 的绝对时间，$D=\sum_y T_y$。先取周期盒的体积极限。则
$$
 \boxed{\qquad
       \limsup_V\frac1{2VU}\int D^2\,d\mu_{hh}
                         \ \lesssim\ T_* .
       \qquad}                                                        \tag{1}
$$
这是把[总时间分数阶矩 (1)](../conductance/duration.md#结论)在按时间取样后提高到一阶。证明使用[单端交换](exchange.md)的稀疏集估计。只需所引文已有的任一固定正分数阶，不需先有 $q$ 的正下界。

## 在一个标记切开

设 $T_B=\sum_{y\in B}T_y$，$\Gamma_r=r^3 b_r$，$g_r=a_r^2$。有限周期盒的真实磁矩记 $m_V,U_V$。下文的全格局部上界在固定 $h,s$ 后对充分大体积使用，可以把常数放大两倍。对任意振幅表 $p$，记 $K_p(i,j)=\langle Y_iY_j\rangle_{p,h}$、$G_p(i,j)=\langle z_i\bar z_j\rangle_{p,h}$、$H_p(i,j)=\langle z_i z_j\rangle_{p,h}$、$m_i^p=\langle X_i\rangle_{p,h}$，所有读数均带相应振幅。令 $B_y^p(f,g)$ 为[两根指定腿](../arm/pairing.md#一枚访问点)，因而
$$
       \int T_y\,d\mu^p_{fg}=2B_y^p(f,g).
$$

令 $\pi$ 表按 $D\,d\mu_{hh}/(2VU_V)$ 取样，并在全程时间中均匀取切口 $x$。有下列等价取法。先按
$$
       d\nu(x,\alpha)=\frac1{VU_V}\,d\mu_{xh}(\alpha)\,m_x^p
                                                                    \tag{2}
$$
对 $x$ 求和并取一臂 $\alpha$，$p$ 是读完这一臂的余振幅。再给定 $(x,\alpha)$，按 $d\mu^p_{xh}(\beta)/m_x^p$ 取另一臂 $\beta$。$m_x^p=0$ 的项省略。反读 $\alpha$ 再接 $\beta$，两臂在 $x$ 的相邻停留相加，便是 $\pi$ 的整条路。确实[标记后保留余图](../pressure/marked.md#保留被选格点)把选中的一次停留分成两次，时间分割的 Jacobian 为一，两个场端的次序按行走方向指定，切开的一次顶点配对给系数 $1/2$。因此总质量的等式是 $B_x(h,h)=U_V$。两臂的时间可在拼接读数中互换。写 $\mathbb E^p_x$ 为上述给定前缀的条件期望，$D^+$ 为 $\beta$ 的总时间。则
$$
       \mathbb E_\nu \mathbb E_x^p D^+
                 =\frac1{4VU_V}\int D^2\,d\mu_{hh}.                 \tag{3}
$$

## 两项已知的时间控制

由[场端总时间](../conductance/duration.md#结论)有 $\mathbb E_\pi (D/T_*)^\zeta\lesssim1$，其中 $\zeta>0$ 固定。对边长 $l\le s$ 的格盒有[局部时间矩 (6)](../conductance/duration.md#一枚标记附近的磁化)
$$
               \int T_Q^k\,d\mu_{hh}\lesssim_k |Q|U\Gamma_l^{k-1}
                 \qquad(k\ge1).
$$
因此若 $z$ 为 $\beta$ 的实际场端，$Q_l(z)$ 是半径 $l$ 的格盒，则对某个 $c>0$，
$$
  \boxed{\begin{aligned}
     \mathbb E_\pi T_{Q_{2l}(z)} &\lesssim\Gamma_l,\\
     \mathbb E_\pi \sup_w T_{Q_{2l}(w)}
             &\lesssim T_*(\Gamma_l/T_*)^c .
  \end{aligned}}                                                     \tag{4}
$$
固定倍率的放大可分盒。首行先用按条数的路径律 $\mu_{hh}/(Vh m_V)$。在此律下 $D/T_*$ 有 $1+\zeta$ 阶矩，且以端点为中心的 $T_{Q_{2l}(z)}/\Gamma_l$ 有任意固定阶矩，由[单端路的体窗矩](../antibubble/tensor.md#一枚普通横腿保留的行和)对端点反读。所用局部矩上界同样在周期盒的上极限成立，证明只用各固定表的物理磁矩，按[正场周期极限](../conductance/frequency.md#扣除场端的电阻)取极限即可。用 Hölder 乘回 $D$ 得首行。

次行取边长与 $l$ 同阶的固定分盒 $\mathcal B$，任一所需盒可由有界个分盒覆盖。对充分大固定 $k$，
$$
 \mathbb E_\pi\frac{\sum_{Q\in\mathcal B}T_Q^k}{D}
                \lesssim_k\Gamma_l^{k-1}.
$$
由 $\max_Q T_Q\le(D\sum_Q T_Q^k/D)^{1/k}$ 和 Hölder，只须 $1/(k-1)\le\zeta$，即得 $c=1-1/k$。这里没有使用 $\mathbb E_\pi D$。

## 一次换端

固定充分小的 $\rho>0$，取 $r=\lfloor\rho s\rfloor$。记 $f_{y,t}$ 是环带 $t\le |v-y|_\infty\le2t$ 上的均匀概率。取小的 $c_0>0$。令
$$
            E(p)=\{y:K_p(y,f_{y,r})<c_0 m^2\}.
$$
对 $y\notin E(p)$，在[中间端换位 (3)](../amplitude/face.md#通过一个中间端换位)中取中间腿 $f_{y,r}$，得
$$
     B_y^p(x,h)\lesssim
           m^{-1}B_y^p(x,f_{y,r})+(U/m) K_p(x,y).                  \tag{5}
$$
因为 $K_p(y,h)=m_y^p\le m_V$，且 $B_y^p(f_{y,r},h)\lesssim m b_r\lesssim m U$，见[保留两根端腿 (2)](vertical.md#保留二荷的两根端腿)。软端版本直接用所引矩阵不等式的非负向量版。

末项对 $y$ 求和再除 $m_x^p$ 后至多 $C U/(hm)$，由 Ward。首项用 $2B_y^p(x,v)=\int T_y d\mu^p_{xv}$，先对 $v$ 求和，得
$$
   \frac1{m m_x^p}\sum_y B_y^p(x,f_{y,r})
        \lesssim \frac{\mathbb E_x^p T_{Q_{2r}(z)}^+}{h m r^3}.
$$
这里 $T^+$ 只读后臂，$z$ 为其场端。取 $\nu$ 平均，按 (4) 首行得 $O(T_*)$。这就控制了 $\mathbb E_\nu \mathbb E_x^p T^+_{E(p)^c}$。

## 余图的坏点体积

设 $Z$ 是[磁化损失 (2)–(3)](../conductance/duration.md#磁化损失的指数矩)用在整条路上的量，$\mathbb E_\pi e^Z\le4$。则
$$
                       \lambda |E(p)|\lesssim Z .                  \tag{6}
$$
事实上若 $m_y^p>m_V/4$ 且环带中至少半数 $v$ 满足 $m_v^p>m_V/4$，则 $G_p(y,v)\ge m_y^p m_v^p$，由 Ginibre 及 $K_p\ge0$。另一方面，由增边、增场和[同号二点 (1)](../antibubble/split.md#先保留实际同点值)，
$$
        0\le H_p(y,v)\le H_{\mathbf1}(y,v)
                    \lesssim m^2 d_s/d_r,\qquad d_j=b_j/g_j .
$$
因 $D_2>2\Delta$，可先选 $\rho$ 使上界小于 $m^2/64$，再取小 $c_0$。用 $2K_p=G_p-H_p$ 可知 $y$ 好。因此坏点数至多是低磁点数的三倍。读完整条路时振幅进一步下降，低磁点只增，用所引损失估计得 (6)。

把 $E$ 分成 $E_t$。从 $t_0=\lfloor c_1 s\rfloor$ 逐次减半取整到一，$c_1>0$ 稍后取小。每次在剩余点中取出满足
$$
                      G_p(y,f_{y,t})\ge c_2 g_t                    \tag{7}
$$
的点归入 $E_t$，最后 $t=1$ 不要求 (7)，收下全部未取点。写 $d=t/s,\ L_t=\lambda |E_t|$。则
$$
           \mathbb E_\nu L_t\lesssim d,\qquad
           \mathbb E_\nu L_t^k\lesssim_k1\quad (k\ge1).             \tag{8}
$$
第二项及第一档由 (6)。其它档的点在上一档不满足 (7)，因 Ginibre，在整条路删去后也不满足。未削弱图的 $G(y,f_{y,t})\gtrsim g_t$，选好 $c_2$ 后用[按 $D$ 取样的二点损失 (9)](../conductance/duration.md#一对普通位置的损失)，得到
$$
  \lambda \mathbb E_\pi
       \#\{ y:G_{\rm 末}(y,f_{y,t})< c_2 g_t\}
            \lesssim \frac{\lambda}{g_t}\frac{m}{h}
            \lesssim \frac{g_s}{g_t}\lesssim t/s .
$$
最后只用 $2\Delta>1$。相邻档尺度可比，故得 (8)。

## 稀疏时间的求和

令 $l=\lfloor s d^{1/8}\rfloor$，取充分大的固定奇数 $M$，再将 $c_1$ 取到足够小，使 $t/l$ 小于[单端交换](exchange.md)所需门槛。对每条后臂从 $E_t$ 内按时间独立抽 $M$ 点。若两两相距至少 $l$ 的概率小于 $1/2$，则有某个半径 $2l$ 的格盒承载这部分时间的至少 $1/(2M^2)$，由并界即可。因此这部分的归一时间均值至多
$$
              C_M(\Gamma_l/T_*)^c\lesssim_M d^{c/8}
$$
用 (4) 次行，$q\le1$ 及 $\Gamma_l/\Gamma_s\lesssim l/s$。

余下部分的时间 $M$ 次幂至多为两倍的分离标记和。记
$$
      A_t=\mathbb E_x^p[T^+_{E_t}/T_*],\qquad
      J_t=\mathbb E_x^p[T^+_{Q_{2t}(z)}/\Gamma_t].
$$
由[单端交换 (1)](exchange.md#结论)及条件 Hölder，
$$
   A_t
     \lesssim_M \mathbb E_x^p[\sup_w T_{Q_{2l}(w)}^+/T_*]
      +d^{-16/M}(b_l/U)
         (L_t^{1-2/M}+L_t^{1+1/M})(1+A_t+J_t)^{1/M}.              \tag{9}
$$
这一步在**前缀给定**后取 $M$ 次根。按 (4) 首行 $\mathbb E_\nu J_t\lesssim1$。再对 $\nu$ 用 Hölder，(8) 给
$$
 \left\|L_t^{1-2/M}+L_t^{1+1/M}\right\|_{M/(M-1),\nu}
                        \lesssim_M d^{1-4/M}.
$$
确实较低幂用一次矩，较高幂在一次、二次矩之间插值。$b_l/U\lesssim (s/l)^2\lesssim d^{-1/4}$。故对充分大固定 $M$，$a_t=\mathbb E_\nu A_t$ 满足
$$
             a_t\lesssim_M d^{c/8}+d^{1/2}(1+a_t)^{1/M}.
$$
若 $a_t\ge1$，将 $a_t^{1/M}$ 除至左边，否则直接代入，均得可按各档求和的正幂。此处一切期望在有限盒中有限，常数于充分大体积一致。加上 (5) 即得 (1)。

## 与横向二荷的关系

写 $S_x=\sin 2\theta_x$。在 $4\langle X_xY_xX_yY_y\rangle$ 中分出两枚 $X$ 互配及各自接场。对 $x\ne y$ 有
$$
       \langle S_xS_y\rangle
           =4 B_x(y,y)+\tfrac12\int T_xT_y\,d\mu_{hh}.
$$
系数见[两处切口 (2)](../antibubble/remote.md#一条实色路)。由 (1)，单独第二项对 $y$ 求和至多为 $C U^2/\lambda$。第一项为两根直接桥的质量，仍须另计。此处只得常数上界，未给 Ward 主项的精确系数。

## 任意固定阶矩

事实上对每个固定 $p_0\ge1$，
$$
                      \mathbb E_\pi(D/T_*)^{p_0}\lesssim_{p_0}1 .  \tag{10}
$$
由此在按条数的两场端路律下也有任意固定阶。证明只需在 (9) 中将奇数 $M$ 选到远大于 $p_0$。

首先，对 (4) 首行的 $T_{Q_{2l}(z)}/\Gamma_l$，在 $\pi$ 下所有固定阶矩都有界。原证明用一次 Hölder 时把单端局部矩阶相应放大即可。次行取 $k$ 充分大，使 $p_0/(k-p_0)\le\zeta$。由同一个分盒不等式和 Hölder，
$$
        \left\|\sup_w T_{Q_{2l}(w)}/T_*\right\|_{p_0,\pi}
              \lesssim_{p_0}(\Gamma_l/T_*)^{1-1/k}.
$$
在 (9) 中将含 $A_t^{1/M}$ 的项用 Young 吸收一半 $A_t$，其余为第一项和
$$
            C_M [B_t(1+J_t)^{1/M}+ B_t^{M/(M-1)}],
       \qquad B_t=d^{-16/M}(b_l/U)
                          (L_t^{1-2/M}+L_t^{1+1/M}).
$$
为取 $p_0$ 阶范数不能直接用 (8) 中的体积**一次**矩支付 $b_l/U\lesssim d^{-1/4}$。改取 $l=\lfloor s d^\epsilon\rfloor$，其中 $0<\epsilon<1/(32p_0)$，仍满足所需分离。此时 $b_l/U\lesssim d^{-2\epsilon}$。在 (8) 的一次矩与充分高固定阶矩之间插值可得
$$
     \|L_t^{1-2/M}+L_t^{1+1/M}\|_{2p_0,\nu}\lesssim_{p_0}d^{1/(4p_0)}.
$$
例如在所需幂大于一时与其三倍以上的阶数插值即可。取 $16/M<1/(32p_0)$ 并用 Hölder，得到 $\|A_t\|_{p_0,\nu}$ 仍以 $d$ 的正幂可和。好点的 (5) 也由 $J_r$ 的各阶矩直接控制。故 $\mathbb E_x^p(D^+/T_*)$ 的 $p_0$ 阶范数一致有界。

最后沿原路记切口以前的时长 $D^-=\ell(\alpha)$。切口在 $[0,D]$ 上均匀，因而
$$
       \mathbb E_\pi D^{p_0}
          =p_0(p_0+1)\mathbb E_\nu
                   [(D^-)^{p_0-1}\mathbb E_x^pD^+].
$$
Hölder 后除去 $\|D\|_{p_0,\pi}^{p_0-1}$ 即得 (10)。这里先在有限盒进行，故除法不预设极限矩存在。
