# 一只公共时钟下的普通桥，保留二荷振幅

**研究推导，待复核。** 对给定报告后仍有两根空轴的球面图，先证带任意其它纵场的二点势比较。继而在可积二荷纪录上，只调整读数的公共时间，不丢弃异常路径，得到普通桥下预测在 $b_R/\sqrt{g_R}$ 单位的任意固定阶强收敛。这里不设 $R g_R$ 或 $b_R/g_R$ 的下界。时钟可以直接用于[随机选档](horizon.md)。结论还不能控制任意大的时钟值。

## 最后一根空轴上的混合三阶

取[实铁磁图](../../../continuity/cone-source.md#实铁磁图)，$X$ 是无场轴，$Y$ 是任一纵轴，$K_{ij}=\langle X_iX_j\rangle$。取实基点，$X$ 整体反号对称。对任意非负窗 $a,c,h$ 有
$$
 \boxed{\quad
    |\operatorname{Cov}(X_a X_c,Y_h)|^2
                      \le 4 K_{ac}K_{ah}K_{ch}.
      \quad}                                                        \tag{1}
$$
这里只剩一根空轴也够。这使三分量在给第一根轴报告后仍可观测第二根。

证明以下实稳定性事实。对基点处非零的实稳定多项式 $P$，沿三个闭锥方向 $a,b,c$ 记 $L=\log P$ 的局部导数，则
$$
                  L_{abc}^2\le4(-L_{ab})(-L_{ac})(-L_{bc}) .
$$
先沿三个开锥方向取三元限制，平移到原点，除以基点值。把第三变量 $z$ 的多项式截到常数和一次项，这一步保实稳定性。确实给定其它两个变量在上半平面时，若常项非零，则一次项与常项的比虚部非正，故截断式在上半平面无零。常项在该域不消失由实特化和 Hurwitz，基点值为一。对任意实 $z$，截断多项式的前两方向 Rayleigh 差 $P_a P_b-P P_{ab}$ 在前两变量取零时非负，等于
$$
          (-L_{ab})(1+z L_c)^2-z(1+z L_c)L_{abc}+z^2 L_{ac}L_{bc}.
$$
这里右侧的导数都用截断前的原点值。齐次化后二元变换可逆，判别式非正即得。闭锥及配分由逼近取极限。用插入 $-\mathrm i X_a,-\mathrm i X_c,Y_h-\mathrm i X_h$ 的三个方向，奇数个 $X$ 项为零，得 (1)。

## 后验仍有根号对数

现有两根空轴 $X,Z$，在这两根轴上耦合相同且无单点二次项。其余轴可有实场及非正二次项，保持[实锥条件](../../../continuity/cone-source.md#实铁磁图)。$K$ 是任一空轴的二点。对 $a,c\ge0$，$H$ 为任意非负对角矩阵，置
$$
    y=a^\top K c,\quad B=\|\sqrt H K\sqrt H\|_{\rm HS},\quad
    Q_a=\|\sqrt H K a\|,\quad Q_c=\|\sqrt H K c\| .
$$
则
$$
 \boxed{\quad
      a^\top K H K c
         \le C y B\sqrt{1+\log_+\frac{Q_a Q_c}{y B}} .
       \quad}                                                       \tag{2}
$$
零因子按连续性解释。特别这对读完任何一份 $Y$ 报告的三分量图逐份成立。

为证此式，在当前图上另读 $Z$，余下 $X$。按[二点势极大值估计](../next/maximum.md#随着读数停止各点的观测)，用其 $K,L$ 分别表示新的 $X$ 二点和 $Z$ 协方差。起初两者相等，由两空轴旋转。此后 $|L_{ij}|\le K_{ij}$ 由[最后一轴比较](../../../continuity/last-axis.md#两个比较)。$K_{ai}$ 的创新系数平方上界由该文 (3) 的 $2 K_{ij}K_{ai}K_{aj}$ 换成 (1) 的 $4 K_{ij}K_{ai}K_{aj}$。因此该文 (5) 仍成立，(6) 的停止概率常数至多加倍，(7) 优化后仍有
$$
       (a^\top K H K c)^2\le C y\,a^\top K H K H K c
$$
（这里已写回初始 $K$）。在 $(Ka)_j/(Kc)_j$ 同一二进组上将 $H$ 限在该组，右侧至多 $C y B Q_a Q_c$，且 $Q_aQ_c\le 2 a^\top K H K c$。各组 $B$ 的平方和不超过总量平方。按[比值分组](../next/bubble.md#按势之比求和)去掉两端，再对中间作 Cauchy 即得 (2)。纵场、报告及窗都只在有限个点时，允许先取周期热力学极限。也允许所有轴同乘一个常数。

## 公共时钟和普通腿的负矩

按[整程稿](../next/stopped.md#设定及结论)的单位，$n=R^3$，$g=g_R$，$b=b_R$，$q=b/g$，取 $1<\kappa<3/2$ 的可积二荷纪录。用 $x=X/\sqrt{ng}$、$y=Y/\sqrt{ng}$、$w=Z/\sqrt{ng}$，$X,Y,Z$ 是带 $\sqrt2$ 的实轴。读数是 $O(v)=v y_D+W(v)$。在包含 $D$、磁窗的定标大盒上定义
$$
  K(v)=\widehat{xx^\top},\qquad
  B(v)=\|K(v)\|_{\rm HS},\qquad
  J_i(v)=n\|K_{i,\cdot}(v)\|^2 .
$$
磁窗 $f$ 用小写单位，$f_j=f_{\rm mac}(j/R)/\sqrt n$，原单位对应 $u_j=f_j/\sqrt{ng}$。取[分离窗](../../saturation/newton/moment.md#一只盒上的范数)或[带正底的大窗](../../elliptic/forecast/start.md#允许磁窗在盒内有正的底)，均取光滑非负窗。令
$$
        r_i(v)=\widehat{X_i x_f},\quad
        I_i(v)=\widehat{X_i Z_i x_f w_f},\qquad
        R_i(v)=r_i(v)/r_i(0),\quad \rho_i(v)=I_i(v)/I_i(0).
$$
由纪录下的初始界，$B(0),J_i(0)\lesssim1$，$r_i(0)\asymp\sqrt g$，$I_i(0)\asymp b$。固定 $L>1+\sup_R B(0)$。用共同的时钟
$$
        A(v)=\int_0^v\max(1,B(s)/L)\,ds,\qquad v(u)=A^{-1}(u).
                                                                    \tag{3}
$$
$v(u)\le u$ 是停时，$\int_0^{v(u)} B(s)ds\le Lu$。每条历史都持续读下去，固定 $R$ 时 $B$ 有确定的有限上界，故 $v(u)\uparrow\infty$。

不用 W，有任意 $p\ge1$ 和任意固定 $T<\infty$ 的界
$$
 \boxed{\qquad
  \sup_{i\in D}\mathbb E\sup_{s\le v(T)}
           \left(J_i(s)^p+R_i(s)^p+R_i(s)^{-p}\right)
                               \le C_{p,T}.
             \qquad}                                                 \tag{4}
$$
$J_i$ 用[行的漂移及变差](curvature.md#三维整盒行平方和的高于一次的幂)，在时钟时间内漂移上界 $2L J_i$，变差率上界 $8L J_i^2$。Itô、Gronwall 及次鞅极大值给首项。$r_i/\sqrt g=\sqrt n (K f)_i\le C\sqrt{J_i}$ 给正矩。

对负矩，[混合导数](../../replica/tilt.md#左右两端分别转动)给
$$
    \frac{d[\log R_i]}{ds}\le
       2\frac{\sum_{j\in D}K_{ij}(K f)_j}{(K f)_i}
       \le C B\sqrt{1+\log_+\frac{C\sqrt{J_i}}{R_i}} .              \tag{5}
$$
末步用 (2)，可把 $H$ 扩至整个大盒上的恒等阵，$\|Kf\|\le B\|f\|$。这一步保留了根号，直接用行范数会给出 $R_i^{-1}$。

记 $Z=-\log R_i$（只在此段局部复用字母）。$Z$ 是连续局部鞅加自身二次变差的一半，初值为零。在 $v(T)$ 前，先排除 $\sup J_i>e^a$，由首项以任意固定幂取矩，概率至多 $C_{p,T}e^{-pa}$。在 $Z$ 首次越过 $a\ge1$ 以前且未触发前项，(5) 给累计二次变差至多 $C_L T\sqrt{1+a}$。故只要 $a\ge C_L(1+T)^2$，越过该水平还需局部鞅越过 $a/2$。指数鞅给出概率至多 $\exp(-c_L a^{3/2}/T)$。任取大于所需矩阶的 $p$ 后尾积分即得 (4)。可先停在正分母离开紧区间时，或在固定 $R$ 直接用高斯似然及初始正性。

## 在普通桥下保留正确的振幅

现在假设 W，沿[磁链子列](../../tensor/apply.md#结论)和前述可积二荷纪录。置
$$
  U_i(s)=\frac{\widehat{X_i Y_i x_f}}{I_i(0)},\quad
  y_i(s)=\frac{\widehat{X_i Y_i x_f}}{r_i(s)},\quad
  c_i(s)=\frac{m_i^{\rm lin}(s)}{r_i(0)} ,
$$
$m_i^{\rm lin}$ 是用原报告在确定精度 $s/(ng)$ 对 $Y_i$ 的最优线性预测。$y_i$ 是给定报告后在普通桥律 $\pi_i$ 下对 $Y_i$ 的预测，该律在报告过滤上的密度为 $R_i$。对任意固定 $T,p<\infty$，$T>0,\ p\ge1$，
$$
 \boxed{\begin{aligned}
 &\Pr\{v(u)=u\ \text{于全部 }u\le T\}\longrightarrow1,\\
 &\sup_i\mathbb E_{\pi_i}\sup_{u\le T}
       \left|
          \frac{r_i(0)}{I_i(0)} y_i(v(u))-c_i(v(u))
       \right|^p\longrightarrow0 .
 \end{aligned}}                                                      \tag{6}
$$
首项也在 $\pi_i$ 下成立（事件属于停时 $v(T)$ 的信息）。次行也在原报告律下成立。$I_i(0)/r_i(0)\asymp b/\sqrt g$；按[三点校准](../../saturation/newton/match.md#固定阶系数的二阶收敛)，也可在次行把绝对值内部换为
$$
             \frac{y_i(v(u))-\alpha q m_i^{\rm lin}(v(u))}
                  {b/\sqrt g}.
$$
此处的 $c_i(v(u))$ 只把确定精度公式沿路径求值，不要求它是任一随机时刻的最优线性投影。

先用[整盒后验](../../replica/noise.md#结论)及 Doob，$\sup_{s\le T}\|K(s)-K(0)\|_{\rm HS}\to0$ 在各固定矩成立。故由 $L$ 的选取有首行。又由[平移回一枚根](../../replica/root.md#平移回一枚给定的根)及鞅极大值，$\sup_{s\le T}|R_i(s)-1|\to0$ 在原律二阶矩成立，平移论证只用 $\|f\|=O(1)$。结合 (4)，$\sup_{s\le v(T)}|R_i(s)^{-1}-1|$ 在所有固定矩趋零。

以 $\Lambda_i$ 表[一访矩阵](../next/stopped.md#设定及结论)的最大特征值，分母为初始一访，$z=x+\mathrm i w$。所引稿的 (4) 给 $\log\Lambda_i$ 漂移绝对值与变差率均至多 $C B$，故
$$
        \mathbb E\sup_{s\le v(T)}
             (\Lambda_i(s)^p+\rho_i(s)^p)\le C_{p,T}.                \tag{7}
$$
确实 $\Lambda_i(0)=O(1)$，累计变差及绝对漂移至多 $C L T$，$\rho_i\le\|f\|^2\Lambda_i$。因此用[整程加权估计 (2)](../next/stopped.md#设定及结论)在确定时间 $T$ 的结论，直接 Hölder 得
$$
          \mathbb E\sup_{s\le v(T)}|U_i(s)-c_i(s)|^p=o(1).             \tag{8}
$$
该稿还给 $\sup_{s\le T}|c_i(s)|$ 的全部固定矩。所求读数是 $U_i/R_i$，故由 (4)、(8) 即得次行。换到普通桥律只须乘 $R_i(v(T))$，再用 (4)。一访偏置也可用 (7) 换律，但不能用 (7) 除以 $\rho_i$。

### 大窗接触根时的细节

这里补足 (8) 及其输入对大窗的适用性。初始一访矩阵范数用[另取分离正方向](../../elliptic/forecast/start.md#允许磁窗在盒内有正的底)。对 $\rho_i$ 的总变差和保留自由端腿的 Hermite 系数，用[接触根的层估计和去对角](../../replica/score.md#端点密度的总变差)。该文在窗加上 $\mathbf1_D/\sqrt n$ 时给出的三步只需窗有统一的 $O(1/\sqrt n)$ 上界、支撑在大盒内且保留原分离正窗的固定倍。这里选大窗满足这些条件。$r_i(0)$ 和 $I_i(0)$ 的校准同样先让窗腿自由，再收缩，见[接触时的系数](bridge.md#证明带正底时的收敛)。上述输入均不需 $R g_R$ 的下界。

还有一处是[端点恢复](../next/stopped.md#只用紧性先恢复端点向量)中式 (6) 的首值，其证明曾使用一远一近。其实只需得到该文 (7)。令 $f^\epsilon$ 删去距当前根 $\epsilon R$ 以内的窗腿，保留分离正窗。对固定 $\epsilon$，用 $f^\epsilon$ 作磁窗，仍读整个 $D$。一远一近现在对每个根适用，常数可依赖 $\epsilon$，从而该文 (6) 的首值有界。总变差和自由腿系数仍由上一段得到，层估计只要求根与反射面分离。故该文 (7) 对 $f^\epsilon$ 成立。若用原窗初始一访作共同分母，只是乘了一个有界的确定比。记以这个共同分母归一的矩阵为 $\mathcal K_i(s)$。其算子范数为 $\Lambda_i(s)$，于是
$$
    \sup_{s\le T}\|\mathcal K_i(s)(f-f^\epsilon)\|
          \le C(\epsilon+R^{-1})^{3/2}\sup_{s\le T}\Lambda_i(s).
$$
最后一个上确界依概率紧，由 (7) 和 (6) 首行。先送 $R$ 后送 $\epsilon$，得到未删窗的端点恢复。该文余下的加权散度只用这一恢复、固定首向量的校准、矩阵微分及无根报告，故同样给出 (8)。这避免假定接触时端点的初始空间高矩。

## 可直接代入选档的精度

取 $u_j=2^{j-1}$，$v_j=v(u_j)$，原格点累计精度 $t_j=v_j/(ng)$。在[随机选档 (1) 至 (8)](horizon.md#随机选档与判据)中用这些随机时刻，$\mathcal F_j$ 取截至 $v_j$ 的全部历史，额外末档仍给出真实 $Y$。对每个固定有限图和每个有限档数 $K$，原不等式及其 (10) 仍成立。

这里需注意 $t_j-t_{j-1}$ 未必在 $v_{j-1}$ 已知。先在 $[0,u_K]$ 上取确定时间网格，将每个 $v_j$ 向上取整，取足够细使各档严格分开。这是可行的，因固定图的时钟速率有确定上界。每小步按尚未到达最后取整停时的指示来读全部 $D$。这是[逐批旋转](../../elliptic/layer.md#同时控制)允许的可预测精度。原能量对每个小步的 $b$ 放宽到可读**本档末**全部报告，给定档末后各小步的最优条件均值相同。形式上也可先将一档内各小步的 $b$ 按精度加权平均，平方凸性给粗档的能量下界。这样得到[随机选档的二次型](horizon.md#对接地项和各批的平方同时取对偶)。从这一步起只要求第 $j$ 档精度在 $\mathcal F_j$ 可测，故消元、选择及尾估计不变。

沿二进网格加细，取通常增广的连续报告过滤，取整停时的过滤向下交为真停时过滤。有限图上精度和其倒数有确定界，$H=r/I$ 在 $\mu$ 下可积，且 $H\ge c_{\rm graph}>0$。由反向鞅收敛及有界收敛，从末档逐次得 $\Omega_j,a_j$ 的收敛（含 $H$ 的条件期望先截断 $H$）。选中各档的预测有界，分母正，故得到真停时版本。

令 $y_j=y_i(v_j)$，$y_0=0$，$e_j,B_k$ 按[该文 (10)](horizon.md#保留大值事件与创新的相关)定义，取 $\epsilon=1$。在全格态，定义非负费用
$$
    \mathcal C_i=
       \sum_{j\ge1}\mathbb E_{\pi_i}\!
          \left[e_j\sum_{k=1}^j k^2 B_k\right]
                          \bigg/\left(\frac{I_i(0)}{r_i(0)}\right)^2 .
$$
则在前述带正底的大窗上
$$
 \boxed{\qquad
       \frac1n\sum_{i\in D}\frac1{\mathcal C_i}\le C_N'\delta ,
       \qquad
       \sup_i\sum_{j\le m}
        \frac{\mathbb E_{\pi_i}[e_j\sum_{k\le j} k^2 B_k]}
                        {(I_i(0)/r_i(0))^2}\le C_m
                         \quad(m\text{ 固定}).\qquad}                 \tag{9}
$$
第一项常数可依赖固定的几何和纪录常数，$\delta=(\mathbb E x_f^2)^2-\mathbb E x_f^4/3$。第一项不用 W，第二项用 (6)。确实，(10) 代入选档 (2) 给左侧各项权重 $u_i^{\rm mag} r_i(0)$，此处 $u_i^{\rm mag}=f_i/\sqrt{ng}\asymp1/(n\sqrt g)$ 是原磁窗系数，权重 $\asymp1/n$。第二项用 $0\le e_j\le1$ 和 $\mathbb E_{\pi_i} B_k=2\mathbb E_{\pi_i}(y_k-y_{k-1})^2$。由 (6)，对每个固定 $m$，前 $m$ 档的任何原律概率趋零事件即使按此单位加权，其费用亦趋零。这里的概率指截至 $v_m$ 的事件，使用 (4) 换律和条件 Jensen 控制 $B_k$。

说明第一项的取限。固定 $R$ 后 $K(v)$ 的各项有确定界且盒子固定，故 $v_j\ge c_R u_j$ 一致于大周期图。对 $j\ge2$，$e_j\le C_R 2^{-j}H_j$，$\mathbb E_{\pi_i}H_j\le\mathbb E_{\pi_i}H\le C_R$，由条件 Jensen 和[去底后的有限能量界](../../elliptic/forecast/start.md#允许磁窗在盒内有正的底)。末档同理。又 $y_j$ 有界，因此 $C_R j^3 2^{-j}$ 支配尾项。先去掉额外末档。对每个固定 $j$，在有限坐标的真实自旋及布朗噪声上耦合热力学极限，报告路径在紧时间区间上一致收敛。后验矩是有限维似然积分之比，分母严格正，在参数紧集上一致收敛。时钟速率下界为一，故逆时钟收敛。$B_k$ 中的条件均值可在第 $k-1$ 档用当前桥后验抽取真实自旋并继续独立布朗增量计算，条件后验同样弱收敛，有限档积分可用有界收敛。所需桥权只含有限个未读颜色的矩。这样传至全格，得到 (9)。

因此若 W 成立，对每个固定 $m$ 和 $A<\infty$，**从第 $m+1$ 档起的上述费用和不超过 $A$ 的根所占比例趋零**。这是保留 $b/\sqrt g$ 单位并截断过小一访比值之后的必要发散。还未证明这些尾和在正比例根上有界。即使在 W 下，每个固定 $T$ 之前时钟以高概率不变，也不能把 (6) 当作不变时钟下罕见历史的矩估计。

## 先取尺度极限后，线性预测要付多少

可以在 (9) 中进一步区分是否存在 $q$ 的正底。记 $\mathcal C_i[j]$ 为第 $j$ 档的单项，$\theta=\kappa/(3-\kappa)<1$。对固定 $j$ 及 $R\to\infty$ 有
$$
    \mathcal C_i[j]\le
            C j^2\, u_j^\theta \min(1,1/(q u_j))+o_j(1)
                      \qquad\text{一致于 }i .                       \tag{10}
$$
所以若 $q\ge c>0$，有
$$
    \lim_{m\to\infty}\sup_{M\ge m}
       \limsup_{R\to\infty}\sup_i\sum_{j=m}^M \mathcal C_i[j]=0 .
$$
这里 $M$ 在取尺度极限时固定。结合 (9)，在这一分支，只有随 $R$ 一起增长的档位还能解释发散。

先证对任意 $u\ge1$ 有 $\mathbb E[m_i^{\rm lin}(u)^2]\le Cg u^\theta$。令 $l$ 与 $R u^{-1/(3-\kappa)}$ 同阶。若此量小于一，直接用有界方差和 $g\gtrsim R^{-\kappa}$。否则将目标 $Y_i$ 拆成边长 $l$ 的邻盒均值及它与均值之差。均值预测的方差不超过本身方差，至多 $C g (R/l)^\kappa$。差的线性预测方差至多 $u/(ng)$ 乘该差与 $Y_D$ 的协方差行的平方和。该平方和至多
$$
                 C n g^2(l/R)^{3-2\kappa}.
$$
确实近于 $C l$ 用普通二点界和 Jensen。距 $i$ 为 $d>C l$ 时，取分离两点的坐标中面，由给定整面后两侧独立及[单点差分 (4)、(5)](../../discovery/tilt/leg.md#普通点的高阶预测和差分)，每项绝对值至多 $C g(R/d)^\kappa l/d$，按壳求平方即得。均值盒可以离开报告盒，检验位置不必是报告点。两部分平衡即得所称上界。

固定 $j\ge2$，在 $v_j$ 处 $R_i,\rho_i$ 依概率都趋一，后者用大窗总变差。又 $v_j=u_j$、$v_{j-1}=u_{j-1}$ 的概率趋一。因此 $e_j$ 除去原律概率趋零的事件后至多为 $C\min(1,1/(q u_j))$，因原精度单位中
$$
    H_j=r_i(v_j)/I_i(v_j),\qquad
    c_j=u_i^{\rm mag}(1/t_{j-1}-1/t_j).
$$
这里 $c_j$ 是选档系数，与前面带根指标的线性预测函数不同。首档同一上界由 $q=O(1)$。余下按 (9) 的一致可积性去掉坏事件。由于 $y_k$ 为 $\pi_i$ 鞅，
$$
       \sum_{k\le j}k^2\mathbb E_{\pi_i} B_k
                         \le 2j^2\mathbb E_{\pi_i} y_j^2 .
$$
右端除以 $(I_i(0)/r_i(0))^2$ 后，由 (6)、线性预测的固定矩、$R_i(v_j)\to1$ 以及时钟在固定档的高概率等同，可换成 $2j^2\mathbb E c_i(u_j)^2+o_j(1)$。用已证线性上界即得 (10)。若 $q\to0$，右侧在 $u_j\sim1/q$ 附近没有一致求和界，即使可以忽略全部 $o_j(1)$ 也不够。
