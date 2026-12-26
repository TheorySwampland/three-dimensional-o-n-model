# 两枚场端之间真实停时以后的稀疏集

**研究推导，待复核。** 取[小目标固定阶矩](visit.md)的内区，三维 $\beta_\chi$ 自由 XY，假设有非零全格距磁极限。图在 $Q_N$ 中保留完整普通边，$h\ge0$ 只支于其外，$W=W_{\lfloor N/8\rfloor}$。设
$$
     1\le R\le c_0N,\qquad W\le\epsilon_0a_R,\qquad
     c_R=W^2/g_R,\qquad U_*=W^2d_R=c_R b_R,\qquad L_R=R^k b_R .
$$
$c_0,\epsilon_0$ 取充分小的固定数，使外场估计适用于 $10R$。$V$ 是边长至多 $R$ 的一块，位于 $Q_{\lfloor N/100\rfloor}$ 内，取体格 $k=3$ 或一张坐标格面 $k=2$。取 $\mu=\mu_{hh,h}$ 的单份实色横向路，保留真实步列与绝对时间，不按总质量归一。以下设 $W>0$，否则窗内所有占据均为零。

在任一到达步停止，已知停点 $u$ 而未读本次停留及终止选择，允许不停止。$E\subset V$ 是停下时已知的任意集合，未停下时置空。可用独立随机性辅助。$T^+$ 只计自停止起的实际时间，包含当次停留。记
$$
     \mathcal I(F)=\frac1{c_R}\int F\,d\mu,\qquad
     Y_E=\frac{T^+(E)}{L_R},\qquad
     m=1+\mathcal I(\mathbf1_{\{\text{停下}\}}),\qquad
     A=\mathcal I(|E|/R^k).
$$
对任意 $0<\alpha<D_2-2\Delta$ 有
$$
 \boxed{\begin{aligned}
  \mathcal I(Y_E)&\le C_\theta m^{1-\theta} A^\theta
                                &&(0<\theta<1-D_2/k),\\
  \mathcal I(Y_E)&\le C_\zeta A^\zeta
                  &&\left(0<\zeta<(1-D_2/k)\frac{\alpha}{D_2+\alpha}\right).
 \end{aligned}}                                                      \tag{1}
$$
第二式不要求预先控制停下质量。相对[一枚普通端的停时](../amplitude/damage.md)，这里两端都在真实纵场上。对活动腿直接去场的分支保留停下时选中集的体积，对其余分支只将有界枚标签放回整个 $V$。

## 以实际二点损失筛点

记 $p$ 为停下时当前振幅，不停时保留初始振幅。$G_p$ 是两端都带上振幅的复点积。由[旋转恒等式 (1)](fractional.md#一对位置的损失)和[外部净荷 (1)](net.md)，在 $V$ 及其 $R$ 邻域内，$1\le t=|y-z|_\infty\le R$ 时有
$$
           \int (G(y,z)-G_p(y,z))\,d\mu
                     \le 2C_h(y+z)\lesssim U_*/d_t .
$$
确实读完全程的二点损失逐路更大。取 $z=y+t e_1$，$e_1$ 沿 $V$。初始 $G(y,z)\gtrsim g_t$ 由[留盒普通桥](../arm/transfer.md#真实外端)和 Ginibre。固定小常数 $c_*$，称 $G_p(y,z)\ge c_*g_t$ 为在 $t$ 好。对任一 $1<\gamma<D_2$，
$$
   \mathcal I(\mathbf1_{\{y\text{ 在 }t\text{ 不好}\}})
                     \lesssim b_R/b_t\lesssim(t/R)^\gamma.           \tag{2}
$$

## 高阶矩只损失固定次幂

以下设 $A\le1$，否则 (1) 由全程一次矩直接成立。取 $D_2<\rho<k$、$0<\theta'<1-\rho/k$。令 $K/R\le d\le d_*$，$t=\lfloor c'dR\rfloor$，其中 $K$ 大，$c',d_*$ 小，均可依赖下文的大奇数 $n$。若逐路 $|E|\le\nu R^k$、$d\le\nu\le1$，且 $E$ 中各点在 $t$ 好，则
$$
            \mathcal I(Y_E^n)\le C_n d^{-16}\nu^{n\theta'}.            \tag{3}
$$
这里 $n$ 可以为任何充分大的奇数。另有末级式
$$
            \mathcal I(Y_E^n)\le C_n R^{16}\nu^{n\theta'}
                        \qquad (R^{-k}\le\nu\le1)                   \tag{4}
$$
只需 $|E|\le\nu R^k$，不筛点。两式都允许按已读信息把不想要的样本的 $E$ 改为空。

令 $l=1\vee\lfloor cR\nu^{1/k}\rfloor$，在 (3) 中取到 $t/l$ 充分小。从 $E$ 中按未来时间比例独立取 $n$ 枚标签。如果它们互距和距 $u$ 均至少 $l$ 的概率不到一半，必有边长 $O(l)$ 的某格块承载至少 $c_n$ 比例。用 $O((R/l)^k)$ 块覆盖，由[全程上矩 (1)](visit.md)得这部分对两式左侧的贡献至多
$$
       C_n(R/l)^k \frac{b_R}{b_l}
                     \left(\frac{l^k b_l}{R^k b_R}\right)^n
               \lesssim_n (l/R)^{(k-\rho)(n-1)}
               \lesssim_n \nu^{n\theta'} .
$$

记 $d\eta$ 为停下的前缀权，故 $m_p(u)d\eta$ 是停下样本的投影，$m_p(u)=K_{p,h}(u,h)$。以 $C_p$ 表含振幅的复荷矩，$\star$ 是纵场共同自由点。对已分离的标签切开时间，在路上交替赋同号双荷，起、末端都为负，见[一端为场的多标记](../amplitude/planar.md#场路的固定阶矩)。放松配偶以后只需估计有限个
$$
   \frac1{c_R L_R^n}\int d\eta\sum_{y_1,\ldots,y_n\in E}^{*}
                               C_p(P),\qquad
           P=2\sum_{i=1}^n\sigma_i y_i-u-\star,\qquad
           \sigma_i=\pm1,\quad\sum_i\sigma_i=1.                    \tag{5}
$$
星号要求上述分离。精度 (3) 中置 $I=\{i:\sigma_i=1\}$、$j=|I|$，
$$
          z_i=y_i+te_1,\qquad Q=\sum_{i\in I}(y_i-z_i).
$$
由筛点条件、跨中心二点至多 $Cg_l$ 及[短偶极乘积](../amplitude/match.md#每次另选辅助位置)，有 $C_p(Q)\gtrsim_n g_t^j$。从差方向中 $u$ 的负腿反向一条链，
$$
          C_p(P)C_p(Q)\le
             \sum_{\xi\in\{y_i,z_i:i\in I\}}
                  C_p(P+u-\xi)C_p(Q+\xi-u).                        \tag{6}
$$

## 只移活动腿

记 $e_\xi=b_t$ 若 $\xi=y_i$，否则 $e_\xi=1$。第一因子由 Ginibre 及[逐点外场界 (1)](../amplitude/external.md)至多
$$
                   C_n W(a_t/a_R)(b_t/e_\xi)b_l^{n-1}.
$$
确实移 $y_i$ 时余下一枚普通腿，移 $z_i$ 时在它旁边还有一枚双荷。

对第二因子把共同自由点还原为纵场，按负腿 $u$ 的真实配偶分类。$\xi=z_i$ 时先用 $p_{z_i}^2\le1$ 消去同点异号。除 $\xi=y_i$ 时的一枚正双荷外都是普通腿。读指定的配偶路之后，其余表由 Ginibre 恢复到原图，仍用逐点外场界。记 $F_\xi=e_\xi g_t^{j-1}$。

* 若 $u$ 去场，保留 $m_p(u)$。余表净荷一，至多 $C_n W(a_t/a_R)F_\xi$。对此项的坐标求和直接沿用
  $$
     \int m_p(u)(|E|/R^k)^n\,d\eta\le c_R A\nu^{n-1}.
  $$
* 若 $u$ 去一枚普通正腿 $y_i$，余表中性，至多 $C_n F_\xi$。把 $y_i$ 放回 $V$，固定它后将这条直配积回前缀。所得 $h$ 到 $y_i$ 的真实路总量至多 $m(y_i)\le W$。
* 若 $u$ 去正双荷 $y_i$，同时保留它的另一条配偶路。该路去 $z_r$ 时，余表中性，至多 $C_n g_t^{j-1}$。把 $y_i,y_r$ 放回 $V$，两路积回至多 $C C_h(2y_i-z_r)\lesssim W b_t$。若另一条去场，余表净荷负一，至多 $C_n W(a_t/a_R)g_t^{j-1}$。只须把 $y_i$ 放回 $V$，积回至多 $C C_h(2y_i)\lesssim b_t$。这里用[一枚或两枚场腿 (1)、(4)](../amplitude/face.md)。

这些恢复均沿原来从 $h$ 出发的指定路辨认已读前缀，见[活动端公式](../../non-gaussianity/clock/active.md#截止到任一前缀)。走到场的另一条路不改变这一指定。去掉停下及已读信息的限制只会增大，因每条恢复的路至多有一次指定停止。其余坐标始终按 $|E|$ 求和。

合计除去 $C_p(Q)$ 及 (5) 的单位，所需上界为
$$
      C_n\nu^{n-2}
           \frac{W^2d_t}{c_R b_R}
           (a_t/a_R)^2 (b_l/b_R)^{n-1}
               \lesssim_n d^{-16}\nu^{n\theta'} .
$$
这里 $d_t(a_t/a_R)^2/d_R=b_t/b_R\lesssim (R/t)^\rho$，且 $b_l/b_R\lesssim\nu^{-\rho/k}$。在 (4) 取 $Q=0$，只可移到 $\xi=y_i$。第一因子至多 $C_n W(a_l/a_R)b_l^{n-1}$。第二因子 $G_p(y_i,u)$ 的直配仍积回 $W$，去场则至多 $Wm_p(u)$。故总上界为
$$
       C_n\nu^{n-1}\frac{g_R}{b_R}
                    (a_l/a_R)(b_l/b_R)^{n-1}
                   \lesssim_n R^{16}\nu^{n\theta'} .
$$
这证明两条高阶矩估计。

## 体积分层

先在单级 (3) 分层，设当前集合的 $\mathcal I$ 平均体积比例至多 $B$。将 $|E|/R^k$ 按二进分档，取 $\nu$ 为档上端，低于 $d$ 者合并作 $\nu=d$。除最低档外，每档有贡献的质量至多 $\min(m,2B/\nu)$。由 Hölder，每档至多付
$$
         C_n d^{-16/n}\nu^{\theta'}
                              \min(m,2B/\nu)^{1-1/n}.
$$
最低档只用 $m$。取 $n$ 充分大，总和至多
$$
          C_n d^{-16/n} m^{1-1/n}
                               [d^{\theta'}+(B/m)^{\theta'}].         \tag{7}
$$

取 $k/(k+\alpha)<p<1$。由[全程分数阶矩 (2)](visit.md)有 $\mathcal I(Y_E^p)\lesssim_p1$。同 (3) 插值得每档也至多付
$$
       C_{n,p} d^{-16/n}\nu^\lambda,\qquad
              \lambda=\frac{n(1-p)}{n-p}\theta'.
$$
在最低档只用此式，其余档与上面的 $2B/\nu$ 一项取小。对 $\nu$ 的几何级数按两项相等处分开，于是总和至多
$$
        C_{n,p} d^{-16/n}(d^\lambda+B^\chi),\qquad
        \chi=\frac{\lambda(1-1/n)}{1-1/n-\theta'+\lambda}.
                                                                        \tag{8}
$$
末级 (4) 的 (7)、(8) 可分别删去方括号或圆括号内第一项，前因子 $d^{-16/n}$ 换成 $R^{16/n}$，因所有非空档都可以用 $2B/\nu$。

对 (7) 从 $d=D=\min(d_*,A/m)$ 开始，每级选出当前好点，从剩余点继续取 $d$ 减半，直至 $d<K/R$ 改用末级。假定 $A>0$。首级 $B=A$，以后每级由 (2) 可取 $B=C d^\gamma$。末级有 $R^{16/n}\lesssim d^{-16/n}$，包括直接从末级开始时。故总和至多
$$
          C_n m^{1-1/n}(A/m)^{\theta'-16/n}.
$$
取 $\theta'>\theta$，再取 $n$ 足够大即得第一式。

对 (8) 改从 $D=\min(d_*,A^L)$ 开始，$L>1/(1-\theta' p)$ 固定。首级和后续各级照样求和，得
$$
     C_{n,p}\big[A^{\chi-16L/n}
         +A^{L(\lambda-16/n)}+A^{L(\gamma\chi-16/n)}\big].
$$
令 $n$ 充分大可取任意低于 $\theta'(1-p)/(1-\theta'p)$ 的指数。使 $\theta'$ 充分接近 $1-D_2/k$，$p$ 充分接近 $k/(k+\alpha)$，得到 (1) 第二式。
