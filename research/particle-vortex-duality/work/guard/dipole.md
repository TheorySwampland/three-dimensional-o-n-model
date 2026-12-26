# 正场内中性整数涡旋组的近距费用与有限部

**研究推导，待复核。** 三维最近邻自由 XY，$\beta=\beta_\chi$，第一轴齐次场 $h>0$。本页看[单格面的真实转角](vortex.md)在互反绕数靠近时的首项和下一阶。先取时间长度和横截面都趋于无穷，随后改变中心位置和场强。主要公式不需要标准柱曲率上界。用
$$
       M=M(h)=E_h\cos\theta_0,\qquad K_h(x)=E_h\sin\theta_0\sin\theta_x,
       \qquad \chi=M/h=\sum_x K_h(x).
$$
令 $Y\in\mathbb Z^2$ 服从把横色位移投到横截面所得的概率律，
$$
                   \Pr(Y=y)=\frac{1}{\chi}
                         \sum_{t\in\mathbb Z}K_h(y,t).
$$
$Y$ 的模取欧氏长度。下面给出只使用真实 $K_h$ 和确定性角图形的公式。

## 一对相反的单位绕数

在每层的两个格面中心 $b_1,b_2\in(\mathbb Z+1/2)^2$ 放绕数 $1,-1$。即把第一轴外场改为同强度、逐点方向
$$
           U(y)=\frac{y-b_1}{|y-b_1|}\,\frac{\overline{y-b_2}}{|y-b_2|}.
$$
写 $r=|b_1-b_2|\ge1$，$\mathcal D_h$ 为负对数配分比除以层数的热力学极限。有
$$
   \boxed{\qquad
       \frac{\mathcal D_h}{hM r^2}
               =\frac{\pi}{2}\,\mathbb E\log_+\frac{|Y|}{r}+O(1).
          \qquad}                                                     \tag{1}
$$
约定 $\log_+(0)=0$。余项一致于 $h,r$。写 $X_r=\sum_{x\in Q_{\lceil r\rceil}}\langle s_0\cdot s_x\rangle_0$。若
$$
                       r\to\infty,\qquad X_r/\chi\to0 ,
$$
则 (1) 有确定的有限部，
$$
   \boxed{\qquad
       \frac{\mathcal D_h}{hM r^2}
               =\frac{\pi}{2}\left(\mathbb E\log_+\frac{|Y|}{r}
                                             +\log 4\right)+o(1).
      \qquad}                                                         \tag{2}
$$
一个应用取 $h=H_s$，有[标准柱界](../../../ising-to-o-n/work/os/vector/twist.md)，且 $X_u/X_s\le C (u/s)^\alpha$ 对 $1\le u\le s$、某个 $\alpha>0$ 成立。取
$$
                     \ell_h=\exp E\log(\max(1,|Y|)).
$$
则 $\ell_h\asymp s$。当 $1\le r=o(s)$，(1) 的右边为 $\frac\pi2\log(s/r)+O(1)$。若还满足 $r\to\infty$，则
$$
             \mathcal D_h
              =\frac{\pi}{2} h M r^2\left[\log\frac{4\ell_h}{r}
                                                        +o(1)\right].
                                                                    \tag{3}
$$
上述盒和比例包括[线代价有界](chord.md#只按盒和使用)以及非零全格距磁极限。与[大间距的对数首项](line.md)相比，近距公式的量纲由 $hM r^2$ 给定。

## 中性组及其确定性有限部

取固定数目 $k$ 的格面中心 $b_i$，固定整数 $q_i$ 满足 $\sum_i q_i=0$，令
$$
  \begin{aligned}
   U(y)&=\prod_i\left(\frac{y-b_i}{|y-b_i|}\right)^{q_i},
       &p&=\sum_i q_i b_i,\\
      r&=\max(1,\max_{i,j}|b_i-b_j|),&
      E_*&=\lim_{R\to\infty}\left[
               \sum_{|y-b_1|\le Rr}(1-\Re U(y))
                         -\frac\pi2 |p|^2\log R\right].
  \end{aligned}
$$
则 $|E_*|\le C r^2$，并且
$$
       \frac{\mathcal D_h}{hM}
                 =\frac{\pi}{2}|p|^2 E\log_+\frac{|Y|}{r}+O(r^2).
                                                                    \tag{4}
$$
只要 $|Y|/r\to\infty$ 依概率，有
$$
       \boxed{\qquad
         \frac{\mathcal D_h}{hM}
             =\frac{\pi}{2}|p|^2 E\log_+\frac{|Y|}{r}
                         + E_* +o(r^2).
            \qquad}                                                  \tag{5}
$$
这里允许 $r$ 有界，$E_*$ 仍是原格和的有限部。当 $p=0$ 时，$E_*$ 就是完整可和的 $\sum_y(1-\Re U(y))$。各中心在尺度 $r$ 上的相对位置可不收敛。

## 热力学极限与弦长

用 $D(\phi)$ 表各磁场端的实角取 $\phi$ 后的负对数配分比。每层同一角表 $\phi$，使 $e^{\mathrm i\phi}=U$，可取 $[-\pi,\pi]$ 内任一主值。先固定场与中心。对横截面及时间都取自由边界。每层代价的极限是所有有限方截面、所有有限层数的每层代价上确界，因为[实角增边](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)对横截面放大不降，对轴向拼接给超加性。任意两轴尺寸都趋无穷时，由保留固定横截面和按固定层数分段得到相同极限。有限性由以下方差上界。

记 $w=U-1$。由[多端角比较 (1)](arc.md)，
$$
 \begin{aligned}
    C_h(\phi)&:=\frac{hM}{4} E\sum_y |w(y+Y)-w(y)|^2
                                  \le\mathcal D_h ,\\
    \mathcal D_h&\le \frac{hM}4 E\sum_y|\phi(y+Y)-\phi(y)|^2
                         \le C_h(\phi)+C hM r^2.
 \end{aligned}                                                       \tag{6}
$$
确实，有限体积的配对权为 $h^2 K_h^\Lambda$。对每个固定 $h>0$，有[与体积无关的指数尾](../../../ising-to-o-n/work/lee/screen.md#正场统一衰减)。在固定的横向点及三维位移上，远离轴端的配对核趋于全格核。对位移 $u$，距 $b_1$ 至少 $C(r+|u|)$ 时角差至多 $C r|u|/|y-b_1|^2$，由中性及远处的连续小角展开。近处总点数至多 $C(r+|u|)^2$，故按横点求和再用指数尾控制所有位移，可送热力学极限。末个不等式用 $x^2-2(1-\cos x)\le C x^4$，因
$$
                 |\phi(y)|\le C\min(1,r/|y-b_1|),
                \qquad\sum_y|\phi(y)|^4\le C r^2 .
$$

## 弦长误差的改进

这一步仅需 $|Y|/r\to\infty$ 依概率。固定大 $B$，切成
$$
            f=\phi\,\mathbf1_{\{|y-b_1|\le Br\}},\qquad g=\phi-f .
$$
记 $a_f=1-\cos f$、$s_f=\sin f$，对 $g$ 同理。则
$$
 \begin{gathered}
     \|g\|_\infty\le C/B,\quad \sum |g|^4\le C r^2/B^2,\quad
     \|a_f\|_1\le C r^2\log(2B),\qquad
     \|s_f\|_1\le C B r^2 .
 \end{gathered}
$$
$D(g)$ 除以层数的极限按 (6) 的证明至多 $C_h(g)+C hM r^2/B^2$。

需要在有限体积控制只开 $g$ 后中心处的期望。写 $m_x^\Lambda$ 为无偏移的磁化，则
$$
   E_g\cos\theta_x\le m_x^\Lambda,\qquad
   E_g\sin\theta_x
         = h\sum_z K_h^\Lambda(x,z)\sin g(z)+O(m_x^\Lambda B^{-3}) .
                                                                    \tag{7}
$$
第一式是[全对齐角比较](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)。为证第二式，在 $x$ 加无偏移的小场腿 $\epsilon$，以该腿相位速度一的 Hessian 为 $H_\epsilon$。令原端角为 $z g$，探针角为 $u$，两参数允许复数。取固定小 $c>0$、$|z|\le cB,\ |u|\le c$。按[锐角下的复 Hessian (2)](../../../ising-to-o-n/work/xy-cft/charge/acute.md#全方向比较)，配分非零且 $H_\epsilon(z,u)$ 的实部非负。因为实角部分的振幅小于 $\pi/2$，虚角部分只给任意实流偏移。将 $H_\epsilon$ 除以 $\epsilon$ 后送 $\epsilon\downarrow0$，所得全纯函数为
$$
                 E_{z g}\cos(\theta_x-u).
$$
以上非零性对 $\epsilon=0$ 也适用，故可在较小复盘直接取极限。该函数中心值为 $m_x^\Lambda$，在固定比例缩小的双盘内模至多 $C m_x^\Lambda$，可沿通过原点的每条复直线用右半平面的 Schwarz 引理。对 $u$ 在零点求一次导数，得到 $E_{zg}\sin\theta_x$ 的同样界。它在 $z$ 上为奇函数，一阶项由零偏移微分为 $h\sum_z K_h^\Lambda(x,z)g(z)$，高阶在参数一的余量由 Cauchy 至多为 $C m_x^\Lambda B^{-3}$。利用 Ward 的行和把 $g$ 换成 $\sin g$，证得 (7)。

因 $f,g$ 支撑不交，在只开 $g$ 的角模型中用 Jensen 加入 $f$，得
$$
      D(f+g)\le D(g)+ h\sum_x[a_f(x) E_g\cos\theta_x
                                              -s_f(x) E_g\sin\theta_x].
$$
代 (7)，送热力学极限，记 $\mathcal K F(y)=E F(y+Y)$。则
$$
    \frac{\mathcal D_h-C_h(g)}{hM}
             \le \sum_y a_f(y)-\langle s_f,\mathcal K s_g\rangle
                                 + C r^2/B^2 .
$$
另一方面，展开 $C_h(f+g)-C_h(g)$ 后右侧的主项恰好出现，另有以下扣减，
$$
    \tfrac12(\langle a_f,\mathcal K a_f\rangle+
                            \langle s_f,\mathcal K s_f\rangle)
                                +\langle a_f,\mathcal K a_g\rangle .
$$
前两项的绝对值至多 $C B^2r^2\Pr(|Y|\le2Br)$。末项至多 $C r^2\log(2B)/B^2$。先取给定序列极限，再令 $B\to\infty$，故
$$
                   \mathcal D_h=C_h(\phi)+o(hM r^2).
                                                                    \tag{8}
$$
此处不能仅以 $|E_g\sin\theta_x|\le C M/B$ 作估计，因为核心中 $|s_f|$ 的和允许按 $B$ 线性增加。
## 两个平移副本的平方差

把 $b_1$ 作为原点，格点相应平移。在 $|y|\ge C r$ 有
$$
          w(y)=-\mathrm i\,p\cdot Jy/|y|^2+O(r^2/|y|^2).
$$
由此在 $|y|>Br$ 将 $|w|^2$ 换成首项平方，全部误差至多 $C r^2/B$。平方的连续积分从半径 $Br$ 到 $Rr$ 为 $\pi|p|^2\log(R/B)$，换成格和的误差至多 $C r^2/(Br)$，由逐单位格的梯度估计及两圈边界长度即得。因 $|w|^2=2(1-\Re U)$，这证明 $E_*$ 存在，且
$$
       \sum_{|y|\le Br}(1-\Re U(y))
             =E_*+\tfrac\pi2 |p|^2\log B+O(r^2/B).
                                                                    \tag{9}
$$
令 $S(u)=\tfrac14\sum_y|w(y+u)-w(y)|^2$，$\overline S(u)$ 是 $u,Ju,J^2u,J^3u$ 四个取值的均值，$D=|u|$。当 $D\ge4Br$ 且 $B$ 充分大，分别在以 $0,-u$ 为心的两只 $Br$ 圆盘中，用近端的 $w$ 代替差。远端的 $w$ 至多 $C r/D$，近端的绝对和至多 $C B r^2$，故两盘对 $\overline S$ 的贡献是 (9) 左端加 $O(r^2 Br/D)$。

两盘以外，将两份 $w$ 换成各自首项，误差至多 $C r^2/B$。确实若两距离为 $d_1,d_2$，误差逐点由 $C r^3(d_1^{-3}+d_2^{-3})$ 上盖。再换成连续积分，同上按导数及两边界至多损失 $C r^2/(Br)$。四个方向旋转平均把连续式中的投影平方换成模平方乘 $|p|^2/2$。所以外片的贡献为
$$
   \frac{|p|^2}{8}
      \int_{|y|,|y+u|>Br}
              \frac{D^2\,d^2y}{|y|^2|y+u|^2}+O(r^2/B)
       =\frac\pi2 |p|^2\log\frac D{Br}
                                  +O(r^2/B+r^2 Br/D).
$$
最后一个等号用复变量 $v=y/(y+u)$，被积式连同面积元变为 $d^2v/|v|^2$。若 $\epsilon=Br/D$，像域由 $|v|>\epsilon|1-v|$ 及 $|1-v|<1/\epsilon$ 给出，径向内外缘分别是 $\epsilon(1+O(\epsilon))$ 与 $\epsilon^{-1}(1+O(\epsilon))$，一致于方向。积分为 $4\pi\log(1/\epsilon)+O(\epsilon)$。

合并 (9)，有
$$
          \overline S(u)=\tfrac\pi2 |p|^2\log_+(D/r)+E_*+o(r^2)
                      \qquad(D/r\to\infty)
$$
一致于点位及 $r$，取 $B$ 与 $\sqrt{D/r}$ 同阶即可。若 $D/r$ 有界，则 $S(u)\le C r^2$，用 (6) 中远处的角差界。因 $Y$ 的律有四次旋转对称性，$C_h(\phi)=hM E\overline S(Y)$。在 (6) 及 (8) 中分别代入即得 (4)、(5)。

## 投影与磁盒和

对 $u\ge1$ 有
$$
                  \Pr(|Y|\le u)\le C \sqrt{X_u/\chi}.               \tag{10}
$$
事实上，取 $D\ge u$，轴向间隔在 $[-D,D]$ 内时，用 $2K_h\le G$ 及[滑动红外上界](../../../ising-to-o-n/work/infrared/scale.md#结论与临界点)付 $C (D/u)^2 X_u/\chi$。外侧用[正场的轴向位置比较](../../../ising-to-o-n/work/xy-cft/arm/twice.md)，$K_h(y,t)\le C\chi/(1+|t|)^3$，因距原点小于 $|t|/4$ 的每项都至少与这一项同大。故外侧付 $C(u/D)^2$。当 $X_u\le\chi$，取 $D=u(\chi/X_u)^{1/4}$，另一情形平凡。这说明 $X_r/\chi\to0$ 足以在 (5) 中使用 $|Y|/r\to\infty$，因为固定倍的 $X$ 之比有上界。

在 (3) 的假设下，$hM\asymp s^{-3}$，$\chi\asymp X_s$，$\rho(h)\le C/s$，由[齐次状态方程及刚度](helical.md)。所以 $E|Y|^2=4\rho(h)/(hM)\le C s^2$，且 $\Pr(|Y|\le u)\le C (u/s)^{\alpha/2}$ 对 $1\le u\le s$ 成立。于是 $\ell_h\asymp s$，且
$$
          E\log_+\frac{|Y|}{r}
                =\log\frac{\ell_h}{r}
                        +O\left((r/s)^{\alpha/2}\right)
                         \qquad(1\le r\le s),
$$
用 $\int_1^r\Pr(|Y|\le t)\,dt/t$ 控制差即可。

## 单位绕数的有限部

取 $q_1=1,q_2=-1$，$r\to\infty$。将横面除以 $r$，中心移至 $\pm(1/2,0)$，可作刚体转动。(9) 保证先用固定半径的 Riemann 和再放大半径即可，圆心换到中点只在外圈有 $O(1/B)$ 的误差。两处角奇点的任意小邻域由有界性控制，故不要求取格方向固定。令 $c=1/2$，作椭圆坐标
$$
             x=c\cosh u\cos v,\qquad y=c\sinh u\sin v,
                     \qquad u>0,\quad 0\le v<2\pi .
$$
距离乘积与 Jacobian 均为 $c^2(\sinh^2 u+\sin^2 v)$，两条半径向量的点积是 $c^2(\sinh^2 u-\sin^2 v)$。故 $(1-\Re U)\,dx\,dy$ 正好是 $2 c^2\sin^2 v\,du\,dv$。半径 $B$ 的截断对应 $u\le\log(4B)+O(B^{-2})$，一致于 $v$。积分为 $\frac\pi2\log(4B)+O(B^{-2})$。扣去 $\frac\pi2\log B$ 后有
$$
                           E_*/r^2\longrightarrow \tfrac\pi2\log4.
$$
于是 (4)、(5)、(10) 分别给 (1)、(2) 及 (3)。
