# 保留整条模长路径的角增压比较

**研究推导，待复核。** 三维最近邻单位球面铁磁，固定有限 $N\ge5$ 和 $\beta>0$，$m_*(\beta)=0$。沿用[高斯枝和重采](../centerstep/stream.md)、[带高斯叶的相位词](../oneaxis/branch.md)。此处一直保留每条枝上从零到当前时刻的全部模长。角传递只有两个参数，末端模长的导数直接进入一个对数鞅，角时间的导数只需用到同一份估计和流量尾界。

记
$$
    m=\lfloor N/2\rfloor,\quad f(t)=2g(t)/t^2,\qquad
    a=4/(642/31),\quad e=5a/2-3a^2,\quad B_*=(4a+2e)/3 .
$$
$g$ 是单平面的体化学势增压。则
$$
 \boxed{\quad
        f(t)\le C_\nu\log^{-\nu}(2/t)
           \qquad\left(0<\nu<\frac{\log m}{\log(2/B_*)},
                                  \quad 0<t\le1\right).
       \quad}                                                       \tag{1}
$$
特别 $B_*>0.50482$。当 $N\ge8$ 时可取 $\nu>1$，故普通自由立方盒固定中心沿全部整数半径收敛。下文不对任意 Gibbs 边界作平移不变假设。

## 记录与转动

用偶周期图，体积 $n$。取时间取向的均匀偏移，有限体积每点增压记为 $g_n$。取 $m$ 张正交平面，在每张上都按[高斯枝 (1)](../centerstep/stream.md#基准与偏移)加中央和局部布朗运动。第一张平面用 $A_i$ 表原点，$C_e$ 表原边 $e=ij$ 的中央，$W_{ei}$ 表该端的标准二维布朗运动。各量以复数表示。所有平面一起的基准联合律为 $\mu$。省略边标，令
$$
     R=|C|,\qquad Z_i(v)=1+v A_i\bar C+W_i(v)=
                  T_i(v)e^{\mathrm i(\eta_i(v)-\arg C)},\qquad
     \tau_i(s)=\int_0^s T_i(v)^{-2}\,dv,\qquad
     k_i(s)=|A_i| R T_i(s).
$$
$k_i,\tau_i$ 各带一个省略的边标。取 $L=\log(1/t)$、$b=t^\delta$，$0<\delta<0.01$。在 $0\le s\le b$，记录各原点及中央的模长和各端至 $s$ 的模长全路径，还可读余下的实坐标。以 $\mathcal R_s$ 表这些资料。

用 $\mathcal Z_{s,u}$ 表[全路径正和 (3)](../centerstep/stream.md#基准与偏移)，其中末时刻取 $s$、偏移取 $u$。在末边 $k_i$ 上记总箭数为 $M_i$，该端净流为 $m_i$，同一原边的两端取向后相等。从中央到叶的角核给出因子 $\exp(-m_i^2\tau_i/2)$。写
$$
       A_{s,u}=\log(\mathcal Z_{s,u}/\mathcal Z_{s,0}),\qquad
       L_i=\mathbb E_u M_i-\mathbb E_0 M_i,\qquad
       H_i=\mathbb E_u m_i^2-\mathbb E_0m_i^2,                       \tag{2}
$$
其中 $\mathbb E_u$ 按给定记录后的正和取。$A_{s,u}$ 是第一平面的角增压，只在需要时补平面标。这和[只读一个时刻的角增压](../centerstep/stream.md#基准与偏移)不同。固定记录后，
$$
               A_{s,u}\ge0,\qquad A_{s,2u}\ge4 A_{s,u}.
$$
第二式可把每个角时间 $\tau$ 用 $d$ 段强度 $d/\tau$ 的圆周链逼近。归一化的 Fourier 系数 $[I_{|j|}(d/\tau)/I_0(d/\tau)]^d$ 趋于 $e^{-j^2\tau/2}$，直接用单边高斯缩放的首项即可。系数在 $[0,1]$，末边的指数级数对固定图和记录绝对可和，故[普通角图的倍乘](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)传到极限。$\tau=0$ 时直接收缩该段。

从 $\nu_*=e^{A_{b,t}-ng_n(t)}\mu$ 出发，按[标记与重采 (5)、(6)](../centerstep/stream.md#标记与重采)得到 $\nu_0$。为一次容纳全部平面，对中央的门槛用所有平面合在一起的欧氏模长，各端的布朗运动截断也用全部平面的一份欧氏模长。计数门槛只用于有初始偏移的第一平面。相同证明仍成立，因为其余有限多份中央与噪声给定原自旋后是普通高斯。记 $I$ 为标记边集。将第一平面与任一张其余平面在原点和中央共同作
$$
          (A,A')\mapsto (A\cos\theta-A'\sin\theta,\
                           A\sin\theta+A'\cos\theta)
$$
及 $C,C'$ 的同一变换。局部 $W$ 不动，用新坐标重算 $Z_i$。所得律记为 $\nu_\theta$。取截断常数充分大时，
$$
 \begin{gathered}
      D(\nu_\theta\Vert\mu)\le Cnt^2,\qquad
      \mathbb E|I|+H(I)\le nt^{50},\\
     R\le C\sqrt L,\qquad 1/2\le T_i(v)\le2
            \quad(0\le v\le b,\quad 0\le\theta\le\pi/2).
 \end{gathered}                                                       \tag{3}
$$
这里 $H(I)$ 是标记集的熵。

## 对数鞅

若 $\lambda$ 是任一联合律，$D(\lambda\Vert\mu)\le Cnt^2$，则
$$
 \boxed{\qquad
       \mathbb E_\lambda\int_0^b\sum_{e,i\in e}
                \frac{L_i(s)^2}{T_i(s)^2}\,ds
                      \le C'n[g_n(u)+t^2].
        \qquad}                                                     \tag{4}
$$
证明时使用基准律 $\mu$ 上的过滤 $\mathcal R_s$。$e^{A_{s,u}-ng_n(u)}$ 是正鞅。事实上它是 $e^{A_{b,u}-ng_n(u)}$ 在该过滤上的条件期望，正是[全路径投影](../centerstep/stream.md#基准与偏移)中把未读末段在守恒流上积掉。也可先取有限多个时刻，再沿加密的时刻取极限。

给定原点和中央后，$Z_i$ 逐端为独立二维布朗运动加常漂移，起点一。$T_i$ 的二次变差为 $ds$，不同端之间交变差为零。沿每条样本路径，有限多端在紧时间段均不碰零。$\tau_i$ 为有限变差，故
$$
        d[A_{\bullet,u}]_s=\sum_{e,i\in e}
                                     L_i(s)^2 T_i(s)^{-2}\,ds .
$$
这里用 (2) 对 $\log k_i$ 的导数。可以先在完整变量的过滤上按 Itô 公式算二次变差，再用连续路径的二次变差与过滤无关。固定图上在有界且离零的记录局部化，末边级数及所需导数一致收敛。

令 $V_s=[A_{\bullet,u}]_s$。正鞅取半次幂给
$$
     \mu\exp\left\{\tfrac12(A_{b,u}-A_{0,u})+\tfrac18 V_b\right\}\le1,
$$
因为指数是起点为一的非负局部鞅。由熵变分、$A_{b,u}\ge0$ 和
$\lambda A_{0,u}\le D(\lambda\Vert\mu)+ng_n(u)$ 即得 (4)。这一推导不需要在 $\lambda$ 下识别各端的适应漂移。

## 角时间的导数

在 (3) 的范围内，逐记录有
$$
 \boxed{\qquad 0\le L_i,\qquad
         0\le H_i\le C(L+L_i)L_i+C t^{10}. \qquad}                 \tag{5}
$$
用前述等强圆周链逼近。先在有限细分上合并 $u$ 和零的两份图，采用[两段支链 (5)](../centerstep/strand.md#强键的斜率)中的双定向。若末边的合并总数为 $N_i$，一套定向的净流条件期望为 $h_i$，则
$$
                    L_i=\mathbb E[h_i^2/N_i],\qquad
                    H_i=\mathbb E h_i^2 .
$$
零分母处取零。第二式因为两份物理净流分别是两套条件独立同律的定向净流的半和与半差，平方相减给出乘积。第一式不依赖这条链上的段数。

普通末边有 $\mathbb E_0 M_i\le k_i\le C\sqrt L$，由实角积分求导。用[单方向计数上界 (2)](../centerstep/strand.md#单向计数的尾)，有
$\mathbb E e^{N_i}\le\exp(C(\sqrt L+L_i))$。所以可在 $N_i\le C'(L+L_i)$ 上用 $h_i^2\le C'(L+L_i)h_i^2/N_i$，其余用 $h_i^2\le N_i^2$ 和指数尾，取 $C'$ 充分大得到 (5)。送细分数趋于无穷时，涉及的末边矩按 (2) 的绝对收敛传递。

## 极小模长上的角分部

记 $U_i=\cos(\arg A_i-\arg A'_i)$，$\rho_i=(|A_i|^2+|A'_i|^2)^{1/2}$，$r_i=|A_i|/\rho_i$，中央也作同一约定。以下为固定点或中央上的估计，常数不随体积变化。对于 $0<d<1/2$，有
$$
 \boxed{\qquad
     \mathbb E_{\nu_\theta}
        \left[\mathbf1_{\{r_i<d\}}\,
               \frac{|\mathbb E_{\nu_\theta}(U_i\mid\mathcal R_s)|^2}{r_i^2}
        \right]\le C L^C d^2 .
          \qquad}                                                   \tag{6}
$$
这一步保持整个 $Z$ 路径不动，补偿转动导致的局部漂移变化。仅保持原布朗运动不动会改变所读的 $T$。

### 给定其余变量

固定一个原点或一个中央，给定 $\rho_i$ 后用四轴单位方向
$$
            w=(r e^{\mathrm i\alpha},\sqrt{1-r^2}e^{\mathrm i\gamma})
$$
作为变量。保留[一处四维条件律](../response/passage-angle.md#一处四维半径的条件律)所用的重采资料，给定其它的原点与中央、旧标记与计数、已被换掉的旧值及不相接的所有布朗运动。相接的各端保留当前的整根布朗运动，这些端在原点时至多六个，在中央时两个，以下合写成 $W$。每端均把全部平面的布朗坐标一起保留。

在四维球面 Haar 及独立 Wiener 律上，条件密度除归一化外具有形式
$$
        |a_1 w_1+a_2 w_2|^{2q} \,e^{V(w,W)}
                   \prod_j\chi(\|W_j\|_\infty/K_B),
         \qquad a_1^2+a_2^2=1,\qquad 0\le q\le CL .                \tag{7}
$$
$K_B=C_1\sqrt{b L}$，$j$ 只取上述相接端。$q$ 是整数，在截断支撑上 $V$ 对球面方向及布朗路径上确界范数的 Lipschitz 常数至多 $C L^C$。说明这个含路径的版本。未重采的原点只接未标记边，其原方向上的各次幂乘起来，由净流守恒恰给 (7) 的单个偶次幂。未重采的中央若连到已重采的原点，相关旧因子仍用给定的旧原点。它自己的偶次幂同样来自两端的共同净流。重采的位置用 $q=0$。每条保留的端或重采的端在当前噪声上都各有一个截断 $\chi$。若未标记的中央和噪声保留但一个端点被重采，该端旧角权只读旧自旋，仍须保留对当前噪声的依赖。

对随这些变量变化的旧正和分子，除去上述偶次幂后只剩各端的 $T_i(b)^{M_i}e^{-m_i^2\tau_i(b)/2}$ 及常数。因旧表在所涉及端也满足 $1/2\le T\le2$，且 $M_i\le CL$，这些对数的 Lipschitz 常数符合要求。旧普通分母的 $\log k_i$ 导数至多 $k_i$，$\tau_i$ 导数的模至多 $C(k_i+1)^2$，由普通末边前两次阶乘矩即可。对方向求导时还可直接用 $k_i$ 导数至多一，故在小模长处也无奇性。实际原点和中央的密度项只读相接边。重采中央的高斯归一因子也有多对数界，因为在截断球内其均值关于原自旋线性且有界。截断均用中央总模长或布朗运动，计数门槛对已给定的标号固定。这证明 (7) 和所述界。

### 保持记录的角导数

只转 $\alpha$，同时把涉及两层的布朗运动作漂移补偿，使各端的 $1+v A_i\bar C+W_i(v)$ 及第二层同式逐个不变。具体即固定路径 $Y_j(v)=W_j(v)+v D_j(w)$，其中 $D_j$ 表当前坐标中的相应复漂移。则
$$
          |D_j|\le C\sqrt L,\qquad |\partial_\alpha D_j|\le C r\sqrt L .
$$
给定 $Y$ 而对 $\alpha$ 求导时，(7) 的密度还须乘上常漂移的高斯因子
$\prod_j\exp\{D_j\cdot Y_j(b)-b|D_j|^2/2\}$，点积按实向量。记这一坐标下条件密度的对数导数为 $J_\alpha$。对零密度点可置零。$Y$ 固定时 $\mathcal R_s$ 不动，故对 $\sin(\alpha-\gamma)$ 分部及条件 Jensen 给出
$$
   |\mathbb E_{\nu_\theta}(U_i\mid\mathcal R_s)|^2
                       \le \mathbb E_{\nu_\theta}(J_\alpha^2\mid\mathcal R_s).
$$
沿单变量 $\alpha$ 用绝对连续性即可，路径上确界也是 Lipschitz 读数。

估计右侧时换回 $(w,W)$ 积分。漂移因子和 $V$ 的对数导数除以 $r$ 后有多对数上界。截断因子的导数用
$|\chi'|^2\le C\chi$，由非负性和二阶导数有界得到。故积分 $|J_\alpha/r|^2$ 时，截断导数项只须在 $\|W_j\|_\infty\le K_B$ 上去掉一个 $\chi$，另付 $C b^2 L/K_B^2$。这不会使各端的积分比发散。确实 $V(w,W)-V(w,0)$ 在整个支撑上为 $O(L^C K_B)=o(1)$，且各原始 Wiener 截断的质量至少为固定正常数。最后由 (7) 的偶次幂产生的平方项，去掉 $r^2$ 后至多把幂次从 $2q$ 降到 $2q-2$ 并乘 $4q^2$，只在 $q\ge1$ 时出现。

为明确小段的积分，置 $l(w)=|a_1 w_1+a_2 w_2|$。$l^{2q}e^{V(w,0)}$ 的上确界除以球面积分至多为 $C L^C$，$q\ge1$ 时将上确界内的幂降二也一样。事实上在任意 $w$ 的 $O(L^{-C_2})$ 邻域都能选到 $w'$，使 $l(w')\ge\max(l(w),cL^{-C_2})$，因为 $l$ 是到一张复直线的正交投影模。$C_2$ 取大使 $V$ 的增量有界。再在 $w'$ 的半径 $c'L^{-C_2}/(q+1)$ 的小球中，$l^{2q}$ 相对于 $l(w')^{2q}$ 只损固定倍，且球体积至少为某个逆对数幂。降二次时额外损失至多 $C L^{2C_2}$。$q=0$ 直接用 $V$ 的 Lipschitz 界。由于 $r<d$ 的 Haar 质量为 $d^2$，以上给出 (6)。

## 在同一份全路径上求导

点号表示沿 $\theta$ 的导数，取 $0<\lambda<B_*$。用帽号表给定 $\mathcal R_s$ 的 $\nu_\theta$ 条件均值。由[全路径相位预测](../oneaxis/branch.md#同时读模长路径)及 (6)，一致于 $0<s\le b$，
$$
     \limsup_n n^{-1}\mathbb E_{\nu_\theta}\sum_{e,i\in e}
                 |\widehat{\dot{\log k_i}}|^2\le C_\lambda t^\lambda .
                                                                     \tag{8}
$$
确实，$\dot{\log |A_i|}=-|A_i'| U_i/|A_i|$，中央同式。先在 $r_i<t^{0.52}$ 上用 (6)。其余按该文带权估计取分母 $|A_i|\vee t^{0.52}$，因为
$(|A_i|\vee t^{0.52})/r_i\le C(1+\sqrt L)$，中央也一样。该文的两平面条件只需使用这两层的原点、中央及布朗记录并保留余下的原坐标。若多保留其余平面的中央或枝，它们在基准律下给定余下原坐标后独立于被测的两层，故仍可使用同一熵变分。也可以从开始只读被测两层及其余原坐标。

在任一 $0<v\le s$，由布朗运动在转动中不动，
$$
      \dot T_i(v)=-v\Re\big[(A_i'\bar C+A_i\overline{C'})
                              e^{-\mathrm i(\eta_i(v)-\arg C)}\big].
$$
每一项都是两层总荷为 $(1,-1)$ 或其反号的单时刻词乘可读系数，系数绝对值至多 $C v\sqrt L$。故同一全路径预测给出
$$
        \limsup_n n^{-1}\mathbb E_{\nu_\theta}\sum_{e,i\in e}
                    |\widehat{\dot T_i(v)}|^2\le C_\lambda v^2 t^\lambda.
$$
可先用介于 $\lambda$ 与 $B_*$ 的指数吸收对数。结合
$\dot\tau_i=-2\int_0^s T_i(v)^{-3}\dot T_i(v)\,dv$，有
$$
      |\dot\tau_i|\le C b^2\sqrt L,\qquad
        \limsup_n n^{-1}\mathbb E_{\nu_\theta}\sum_{e,i\in e}
                     |\widehat{\dot\tau_i}|^2\le C_\lambda b^4t^\lambda .
                                                                     \tag{9}
$$
这里各时刻可随体积选取，因而一致上界可以用于积分。

由 (2)，
$$
          \dot A_{s,u}
                 =\sum_{e,i\in e}
                   \left[L_i\dot{\log k_i}-H_i\dot\tau_i/2\right].
$$
在固定有限图上，可先用原 $\nu_0$ 的样本求导，随后取期望。两张平面的复坐标对几乎每个样本沿整段转动不经过零，因有相对于连续基准的密度。$\mathcal Z_{s,u}\ge1$，末端强度有界，故固定体积时流矩有与方向无关的有限界。对数模长导数中 $r^{-1}$ 的一次矩有限，由 (7) 证明中的密度上界即可。因而沿角积分可交换次序。给定记录以后，末式的两个速度均可换成帽号量。

将 $s$ 在 $[b/2,b]$ 上作均匀平均，记为 $\operatorname{Av}_s$。对 (5) 中的 $L L_i$ 用 (9)，$L_i^2$ 用逐表的 $C b^2\sqrt L$。再合并 (4)、(8) 和 Cauchy，得到
$$
 \begin{aligned}
   \limsup_n n^{-1}\operatorname{Av}_s
      |\nu_{\pi/2} A_{s,u}-\nu_0 A_{s,u}|
     &\le C_\lambda t^{\lambda/2} b^{-1/2}
                              \sqrt{g(u)+t^2}\\
     &\quad+C b\sqrt L\,(g(u)+t^2)+C t^{10}.
 \end{aligned}                                                       \tag{10}
$$
第一行吸收了因子 $1+L b^2$。极限先送时间周期再送横向正方形周期。故给定 $\ell<B_*$，先选 $\lambda>\ell$ 再选 $\delta<\lambda-\ell$，则右侧至多为 $\epsilon g(u)+C_\epsilon t^\ell$，其中 $\epsilon>0$ 可任取，$t$ 充分小。

## 起点与共同终点

每个 $s\in[b/2,b]$ 有
$$
                 \nu_0 A_{s,t}\ge n g_n(t)-Cnt^{10}.               \tag{11}
$$
在重采前这是熵非负。仿照[保留起点](../centerstep/stream.md#保留起点的角增压)用重采前后的同一份样本。改变只在接触标记端点的原边，末边强度仍按原证明用对数变化乘旧偏移的总箭数条件均值。这里的旧总箭数也有该证明所用的固定阶矩，因为按整条路径积分后，取给定净流的总箭数是同一末端 Bessel 律。角时间在旧偏移分子的切平面下界中只须付**新**角时间乘旧净流平方均值的一半，原角时间项非负可舍，新角时间至多 $4b$。普通分母的两图对比则可在这些边把两端的末边作用都撤去。未接上的归一化角热核积分为一，撤去时对数变化至多为被撤的 $k_i$ 之和。这样不需要估计原角时间的高矩。由标记尾界及 Cauchy 即得 (11)。

令 $u=2^j t$，$j\ge0$ 整数，$u\le1$。由倍乘和 (11)，
$$
                    \nu_0 A_{s,u}\ge 4^j n[g_n(t)-Ct^{10}] .
$$
将 (10) 分别用于第一平面和其余各平面间的交换。为共同读取终点，先从 $\nu_0$ 取全部原点和中央，再给定这些量，逐平面独立取一份**第一平面**的局部布朗运动整表，均按它在 $\nu_0$ 中的条件律。记此试验为 $\chi$。由基准中各噪声独立，链式熵给
$D(\chi\Vert\mu)\le m D(\nu_0\Vert\mu)\le C_mnt^2$。第一平面的角增压均值未变。对第 $k$ 张其它平面，它在 $\chi$ 中的均值恰为相应的 $\nu_{\pi/2} A_{s,u}$。确实转到终点时第一平面的 $A,C$ 同时变为该平面原有的 $-A,-C$，所以 $A\bar C$ 不变，而局部布朗运动沿程仍是第一平面那一份。

于是各平面的均值可以在 $\chi$ 下相加。熵变分后，基准 $\mu$ 中各平面给定原点平方半径后独立，按高斯边及角核还原得到各正交平面共同偏移的配分。此对数配分比除以 $n$ 的逐次极限仍为 $g(u)$，见[正交平面荷合并](../../../ising-to-o-n/work/continuity/charge-sum.md#定理)。综合 (10)、(11)，吸收 $4^j t^{10}\le t^8$，得
$$
        m\,4^j g(t)\le (1+\epsilon)g(u)+C_\epsilon t^\ell
                    \qquad(\ell<B_*,\ \epsilon>0).                 \tag{12}
$$
选 $u\in[t^\kappa,2t^\kappa)$，$\kappa<\ell/2$，除以 $m u^2/2$。按[固定中心迭代](../centerstep/center.md#迭代与固定中心)得到 (1)。特别 $m\ge4$ 时可取 $\nu>1$，故 $g(t)t^{-2}\log(1/t)\to0$。按[柱端角代价及半步采样](../../../ising-to-o-n/work/center-plane/tilt-cost.md#结论)即得所称自由盒中心收敛，亦适用于有界长宽比的普通自由长方盒。

这里仅在已由采样得到平移不变性后使用 [Barez 定理 1](https://hexagonmath.org/pdf/2612.07648v1#page=1) 的零磁化分类。它的定理 2 给出体磁化起点的零磁化条件。[Goel 书面稿定理 11.1](https://zenodo.org/records/25484460/files/xy_heisenberg_continuous_transition_v1.pdf#page=20) 是二、三分量的中心平均，[作者 Lean 范围](https://github.com/david44hello/paper_xy_heisenberg_continuous_transition/blob/89ea0f5e6550058334c6b799cef09db5001f4281/lean/README.md#L25) 也未包含此步。两者未用于固定中心的逐点结论。[Qiu 定理 1.2](https://arxiv.org/pdf/2612.26587v1#page=3) 的同向外边界不覆盖任意 Gibbs 外界，本文也没有从普通自由盒推出该更强结论。
