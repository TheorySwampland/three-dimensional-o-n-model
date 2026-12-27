# 一对磁腿缩到同一点后余下的正测度

**研究推导，待复核。** 采用[四阶漂移](drift.md#结论)的模型、取态、W、平稳样本和完整四阶极限 $S$，本页取零漂移分量。固定该样本，先送格距。以 $G$ 记它的磁核，令
$$
                 p(r)=\int_{|u|\le r}G(u)\,du,\qquad
                              q(r)=r^3/p(r).
$$
$\beta\in(1,2]$ 为磁盒和的双向增长幂，故 $p(r)=r^{\beta+o(1)}$ 于零处。仍用 $B_r(z)$ 表示球或其指示，固定光滑非负函数 $\psi$，$\mathbf1_{B_1}\le\psi\le\mathbf1_{B_2}$，取
$$
             b_{z,r}(x)=\frac{\psi((x-z)/r)}{p(r)},\qquad
             e_{z,r}=\frac{b_{z,r}}{\sqrt{q(r)}} .
$$
$e_{z,r}$ 的普通磁方差有一致正上下界。

## 结论

沿[内端回归](drift.md#结论)的 $r\downarrow0$ 再取子列，存在正测度族
$$
       \mu_z(f,h)=\lim_{r\downarrow0} S(e_{z,r},e_{z,r};f,h)
                    \qquad(f,h\text{ 连续紧支}).                    \tag{1}
$$
它关于 $f,h$ 对称且半正定，随 $z$ 共同平移。对任意非负非零连续紧支 $f$ 和任意 $z$，
$$
                      \mu_z(f,f)\gtrsim (G f)(z)^2 .                \tag{2}
$$
固定内紧集和这样的 $f$，还有
$$
 \begin{aligned}
       \mu_z(b_{z,s},b_{z,s})&\asymp1,\\
       \mu_z(b_{z,s},f)&\asymp_f1
                         \qquad(0<s\le s_0).                        \tag{3}
 \end{aligned}
$$
这里 $s$ 在 $r$ 的极限以后变化，球心 $z$ 在该紧集上一致。

取[三色报告](shell.md#设定与结论)的 $J=\operatorname{diag}(1,-1,-1)$，$\ell=(1,1,0)$，$Q=B^\top B$ 为任意连续紧支的逐点表。令 $G$ 在三个色上相同，
$$
                    P=(I-Q J G)^{-1}.
$$
只要 $I-BJG B^\top$ 有严格正底，对任意两枚逐点闭未来的连续紧支列 $n,m$ 就有
$$
                  \boxed{\quad
                        \mu_z(\ell P n,\ell P m)\ge0 .
                    \quad}                                         \tag{4}
$$
$B$ 的每行取[逐点实锥](../blocktilt/boost.md#实锥)容许的类空行，或在保持严格正底下取其一致极限。只使用实横色行时正底自动成立。报告支撑可以包含 $z$。特别对任意非负连续紧支窗 $f,h,c$，$c\ne0$，
$$
           \mu_z(f,h)\le
               2\left(\sup_{\operatorname{supp}h}
                       \frac{G h}{G c}\right)\mu_z(f,c).            \tag{5}
$$
这个方向与[原来的一次缩放](contact.md#局部单位及报告)不同。那里把零方向放在大窗上，要求小窗自配低于接触量级。此处让重复的零方向本身落在小窗上。

## 先把各邻域用同一标准比较

在固定紧集内略去球心。对全部小半径 $0<t\le s$ 有
$$
 \begin{gathered}
          d(b_s)\lesssim q(s),\qquad
          S(b_s,b_s;b_t,b_t)\lesssim q(t),\\
          d(b_r)\gtrsim q(r)
                   \qquad(r\text{ 在回归列上}).                    \tag{6}
 \end{gathered}
$$
首、末项分别用[漂移比较 (4)、(5)、(7)](drift.md#漂移为零时的有界性)。首项只需 $D(j)\le C$ 于 $j\le0$，非二进处由盒的包含和 $p(2s)\le8p(s)$ 即可。末项用回归上的 $D(j)\gtrsim1$。

要得第二项，写 $u_s(h)=S(b_s,b_s;b_s,h)$，这是非负测度。在 $B_{4s}$ 中有密度且一致有界。确实令 $h$ 光滑且模至多一，导数用共同平移换到三份 $b_s$，则
$$
       |u_s(\partial^\alpha h)|\lesssim_\alpha
                   s^{-|\alpha|}p(s)d(b_{8s})
                     \lesssim_\alpha s^{3-|\alpha|}
               \qquad(\operatorname{supp} h\subset B_{5s}) .
$$
用到[四窗由一窗支配](../summable/average.md#两对变量的正性)。缩到固定球后各阶分布导数均为有界测度，乘截断再作 Fourier 展开即给所述密度。因此 $u_s(b_t)\lesssim q(t)$。若 $4t\le s$，在 $b_t$ 的支撑上 $G b_s\gtrsim1$，$G b_t\lesssim1$。用[两次横向报告 (1)](four.md#结论)得 (6) 第二项。若 $s/4<t\le s$，直接用一窗支配即可。

现在设 $r$ 在回归列。对每个紧集的固定光滑上包络 $a$，由[光滑大窗 (7)](four.md#一条光滑大窗)，
$$
          M_r(a,a)\lesssim_a1,\qquad
             M_r(f,h):=S(e_r,e_r;f,h).
$$
$M_r$ 是正测度，固定球心为零逐紧集取弱极限。随后将两个测试同时平移即得全部 $z$，在平移紧集上一致。对任何非负非零 $f$，从
$$
         c q(r)\le d(b_r)
          \lesssim
            \left(\sup_{\operatorname{supp}b_r}
                         \frac{G b_r}{G f}\right)^2
                            S(f,f;b_r,b_r)
$$
得到 (2)，用 $G f$ 连续及 $G b_r\lesssim1$ 即可。(6) 第二项和 (2) 得 (3) 首式。

## 报告也可接触球心

取足够大固定盒包含全部所涉支撑，$P$ 如 (4)。令
$$
       X=e_r(1,-1,0)^\top,\qquad
                  P X=X+Y_r .
$$
则各分量有共同非负连续包络 $w_r$ 满足
$$
         M_r(w_r,w_r)=o(1),\qquad d(w_r)=o(1).                       \tag{7}
$$
给出与对角奇异性有关的细节。令 $\rho=3-\beta+\epsilon<2$，$\epsilon>0$ 足够小，$G(x)\lesssim |x|^{-\rho}$ 直至盒的直径。$P$ 在一次空间有界。事实上 $Q J G$ 在该空间紧，卷积核截去近对即可；其四次迭代将一次空间送到连续函数空间，因为截在盒直径内的差核属于 $L^{4/3}$。故齐次解也在二阶空间，由正底消去，Fredholm 择一即得有界逆。$P$ 也保持连续性。于是
$$
     \|Y_r\|_1\lesssim\|X\|_1\lesssim\sqrt{q(r)},\qquad
     |Y_r(x)|\lesssim\sqrt{q(r)}(r+|x-z|)^{-\rho}.
$$
后式将 $Y_r=Q J G(X+Y_r)$ 迭代四次，末项用一次范数。其余卷积的核仍受 $C|x|^{-\rho}$ 控制，可按两个传播距离中较大者分开。

因此可用一份固定光滑上包络 $a_0$，取
$$
         w_r=C\sqrt{q(r)}
             \left(a_0+\sum_{\substack{s=2^j r,\ j\ge0\\s\le s_0}}
                                   p(s)s^{-\rho} b_{z,s}\right).
$$
括号内每个窗在 $M_r$ 的半范数下有界，见 (6)。其磁势也一致有界。各项系数连同前因子的总和为
$$
       O\left(\sqrt{q(r)}
                 \left[1+\sum_{s=2^j r\le s_0,\ j\ge0}
                                       s^{3-2\rho}\right]\right)=o(1).
$$
确实 $\sqrt{q(r)}=r^{(3-\beta)/2+o(1)}$，即使和由最小尺度控制，留下的指数也是 $3(\beta-1)/2-2\epsilon+o(1)>0$。由半正定性以及[四腿磁势界 (6)](four.md#各腿分别取不同窗)得到 (7)。

## 从同一份报告读两根标记

取 $t>0$，以 $E=X+t n,\ F=m$ 读[三比一负累积量的符号](contact.md#只读一根零方向分量)。这里 $r$ 及所有报告都在格距极限后再变化。若要用多行类空表，按[逐格全色报告](../harmonic/report.md)在同份报告中读出有限个极化点即可。负累积量按四阶极限单位记为 $\mathcal K$，则
$$
   0\le\mathcal K(X+Y_r+t P n,X+Y_r+t P n,X+Y_r+t P n,Pm).
$$
三份 $X$ 的项为零。两份 $X$ 的项为
$$
           6t\,M_r(\ell P n,\ell Pm)
                      +6 M_r(\ell Y_r,\ell Pm) .
$$
第二项趋零，由 (7) 和 Cauchy 即可。只有一份 $X$ 的项由两对的 Cauchy 至多为 $O(t^2)+o_t(1)$，具体以 $b=w_r+t a$ 和 $a$ 支配两类标记，$a$ 是两份固定报告输出的非负光滑包络。展开含 $w_r$ 的项，第一对若为 $e_r,u$，另两根的包络为 $v,w$，就用
$$
          |S(e_r,u;v,w)|\le\sqrt{M_r(v,w) S(u,u;v,w)}
$$
于拆开的非负窗。由 (7) 和四腿磁势界，每个含 $w_r$ 的项均消失。零份 $X$ 的项为 $O(t^3)+o_t(1)$。先送 $r\downarrow0$，再除 $t$ 送 $t\downarrow0$，得 (4)。

给定 $f,h,c$ 如 (5)，取 $m=(f,0,0),\ n=(c,c,0)$。若 $\alpha Gh<Gc$ 于 $h$ 的支撑，沿第一横轴放精度
$$
                         v=\frac{\alpha h}{G c-\alpha G h}.
$$
则 $\ell Pm=f,\ \ell P n=2c-\alpha h$。将 $\alpha$ 增至允许上限，得 (5)。取 $h=b_{z,s}$、$c=f$，第一窗也取 $b_{z,s}$，由 (3) 首式得到次式的下界，上界由 Cauchy。至此全部结论成立。

进一步，(5) 给出各紧集上两个边缘的局部绝对连续性。对开集 $O$ 内的 $0\le h\le1$，右侧的势比至多为 $C |O|^{1-\rho/3}$，用一份固定 $c$ 即可。由正则性可传到有界可测窗。因此 (3) 中也可用 $B_s(z)/p(s)$，只须在内外半径间夹逼。
