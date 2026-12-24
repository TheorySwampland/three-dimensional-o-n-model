# 秩一增边前后，团簇质量在平方根尺度有空档

**研究推导，待复核。** 取[秩一正增边](../arrival/polemode.md#固定增边参数)的图、$f,\tau,\delta=1-\tau$，另要求所用纪录是[纯张量牛顿平台](../reconnect/sign.md)，即 W、$K_0=0$、$\alpha>0$ 和 $G(x)=1/|x|$。适用三维最近邻周期磁化率端点 $\beta_*$ 的任意固定有限 $N\ge3$。用 $X_i=\sqrt2\,s_i^1$，用 $X(h)$ 表未乘 $\sqrt\delta$ 的磁窗，$X(f)$ 在增边前单轴方差精确归一，$(f,f)_G=1$。极限均按有限偶周期体积、$R$、$\delta\downarrow0$ 的顺序，写收敛到零时容许内两项取上极限。

## 结论

令 $\mathcal A$ 为全部格点上该色的绝对值。增边后，对每份固定实光滑紧支窗 $h$，
$$
   \boxed{\qquad
      \mathbb E\operatorname{Var}\big(X(f)X(h)\mid\mathcal A\big)
                               \longrightarrow0 .
                \qquad}                                             \tag{1}
$$
这里平方误差用的是**未乘 $\delta$** 的乘积，特别可取 $h=f$。比[从高斯向量的二次型恢复平方](../arrival/polemode.md#条件符号的后果)多保留了两层误差。

按[一轴的符号](../reconnect/sign.md#两轴的独立符号)记 $u_C(h)$ 为一个开块的磁权，仍未乘 $\sqrt\delta$。有两套不同的结论。

* 在增边后的整张图上开边，取 $C_*$ 使 $u_{C_*}(f)$ 最大。则
$$
  \boxed{\qquad
        \delta^{-1}\sum_{C\ne C_*}u_C(h)^2
                          \ \longrightarrow\ 0\quad\text{依概率}.
                   \qquad}                                          \tag{2}
$$
* 仍按增边后的自旋律抽样，但只在原最近邻边上开边。对任意固定 $A<\infty$，
$$
  \boxed{\qquad
        \delta^{-1}\sum_{C:\ u_C(f)\le A\sqrt\delta}u_C(h)^2
                         \ \longrightarrow\ 0\quad\text{依概率}.
                  \qquad}                                           \tag{3}
$$
因此在原边表上，以趋于一的概率没有一枚 $u_C(f)$ 落在 $[a\sqrt\delta,A\sqrt\delta]$，其中 $0<a<A$ 任意固定。这个结论没有说明大于该空档的原边开块只有一个。

## 用平方恢复正交磁场，再回来恢复平方

固定 $0<\delta<1$。由[单块平方的条件恢复](../thickness/square.md#总平方半径为一时)，在零场给定 $\mathcal A$ 就能以格点读数逼近
$$
                         P(k)=\tfrac12\int k(x){:X(x)^2:}\,dx .
$$
具体是先取平滑的磁平方窗，按 $\mathcal A$ 作条件均值，扣去零场定心常数，再将平滑半径送零。其与实际平滑平方窗的差在任意固定阶趋零，因二阶收敛可与更高固定阶矩插值。增边后仍可用**同一套原参数读数**，因为固定 $\delta$ 时相对密度 $e^{\tau |X(f)|^2/2}$ 除以归一常数有某个高于一次的矩界，见[固定增边参数](../arrival/polemode.md#固定增边参数)。向量指数中的 $|X(f)|$ 在这里含全部颜色。先对固定平滑半径取有限维联合极限，再去平滑，得到与实际磁窗联合的倾斜高斯平方 $P$。所有常数扣除都用增边前的协方差。以下每步只要求有限套这样的读数及固定阶逼近。

在倾斜极限中写
$$
   p_f=G*f,\quad Z=\sqrt\delta\,X(f),\qquad
     X=p_f X(f)+X^\perp,\quad X^\perp(f)=0,
       \qquad m_h=\int h p_f .
$$
$Z$ 标准正态，与 $X^\perp$ 独立，后者的律不依赖 $\delta$。$p_f$ 光滑且在各紧盒有正下界。写
$$
        B(k)=\tfrac12\int k\,{: (X^\perp)^2 :}
                    -\tfrac12\int k p_f^2 .
$$
冒号按 $X^\perp$ 本身定心。于是
$$
        P(h/p_f)=\tfrac12 m_h X(f)^2
                         + X(f)X^\perp(h)+B(h/p_f).
                                                                    \tag{4}
$$
取 $h=f$ 有 $m_f=1$。因此
$$
 \begin{split}
      2\delta P(f/p_f)&= Z^2+O_{L^p}(\delta),\\
      \sqrt\delta\,[P(h/p_f)-m_h P(f/p_f)]
                           &= Z X^\perp(h)+O_{L^p}(\sqrt\delta)
 \end{split}                                                        \tag{5}
$$
对每个固定有限 $p$ 成立。右端联合主项的律不依赖 $\delta$。

对任意固定 $k$，$B(k)$ 可在二阶均方用有限个 $X^\perp(h_j)$ 的偶二次多项式逼近。由局部平方积分及点分裂，先将两个磁场平滑再作 Riemann 和即可。这个多项式在把整份 $X^\perp$ 换成 $\operatorname{sgn}(Z)X^\perp$ 后不变。而 $Z^2,Z X^\perp(h_j)$ 已经确定后者，因 $\Pr(Z=0)=0$。因此对任意给定精度，有一份固定的有界连续函数，作用于 (5) 右侧主项后在二阶均方逼近 $B(k)$。可先截去 $|Z|$ 小及磁窗大的区域，再作连续截断。将输入换成 (5) 左侧仍保留任意指定的略大误差上界，只需 $\delta$ 足够小。现在用
$$
       X(f)X(h)=P(h/p_f)+m_h P(f/p_f)
                              - B(h/p_f)-m_h B(f/p_f) .
$$
对每个固定 $\delta$，先把有限套 $P$ 换成由 $\mathcal A$ 读出的近似，再按上述精度取上极限。所得逼近误差不受 $X(f)X(h)$ 尺度增长影响，因为前两项对固定 $\delta$ 可逼近到任意精度，最后两项的误差绝对趋零。条件均值给更小的均方误差，得 (1)。

## 增边后的整套开块

对非负 $h$，再给出全图开边以后，令符号为 $\sigma_C$。条件方差是
$$
     \sum_{\{C,D\}:C\ne D}
        \big[u_C(f)u_D(h)+u_D(f)u_C(h)\big]^2
         \ \ge\ u_{C_*}(f)^2\sum_{C\ne C_*}u_C(h)^2 ,
$$
左侧按无序对求和。由 (1)，其期望趋零，而 $\sqrt\delta\,u_{C_*}(f)$ 依分布趋于标准正态的绝对值，见[秩一图](../arrival/polemode.md#条件符号的后果)。这证明 (2)，也证明左端限在 $\sqrt\delta\,u_{C_*}(f)\ge c_0>0$ 时在一次平均趋零。带号 $h$ 用非负包络即可。

## 只开原边

给出 $\mathcal A$ 和原最近邻边表，条件于这些资料后原块符号的权是
$$
                  \exp\left\{\frac{\tau}2
                              \left(\sum_C u_C(f)\sigma_C\right)^2\right\}
$$
乘独立等概律。的确，先给出全部绝对值也可得到此式。其它色的角积分或符号积分与本轴符号无关，新增同点自项在给出绝对值时为常数。令
$$
             H=\tau X(f)+\sqrt\tau\,Z',\qquad
                         Z'\sim\mathcal N(0,1)
$$
的噪声独立。再给出 $H$ 后各原块符号独立，均值 $\tanh(H u_C(f))$。这是将上述权与高斯密度相乘直接配方。

以下先取 $h$ 非负。记 $a_C=u_C(f),\ b_C=u_C(h),\ t_C=|\tanh(Ha_C)|$，
$$
                         L=\sum_C a_C t_C .
$$
给定 $\mathcal A$、原边和 $H$ 后，$L$ 正是取共同符号 $\operatorname{sgn}H$ 后的 $X(f)$ 条件均值。$\sqrt\delta L$ 依分布趋于标准正态的绝对值。确实 $H/\tau$ 与 $X(f)$ 的二次距离有固定上界，条件均值与 $X(f)$ 的距离只会更小，而且 $\sqrt\delta X(f)$ 本身有标准正态极限。

在 $X(f)X(h)$ 中按各块中心化符号的次数正交分解。只留一次项的方差下界为
$$
     \sum_C (1-t_C^2)
       \left(a_C\sum_{D\ne C} b_D t_D+
                         b_C\sum_{D\ne C}a_D t_D\right)^2
         \ \ge\
     \sum_{C:\,a_C\le A\sqrt\delta}
             \operatorname{sech}^2(H a_C)b_C^2 (L-A\sqrt\delta)_+^2 .
$$
由 (1)，右端期望趋零。对任意 $c_0>0,\ K<\infty$，在
$\sqrt\delta L\ge c_0,\ \sqrt\delta |H|\le K$
时，右端在充分小 $\delta$ 下至少为
$c_0^2\operatorname{sech}^2(K A)\sum_{a_C\le A\sqrt\delta} b_C^2/(4\delta)$。
两项限制丢失的概率可任意小，因 $\sqrt\delta H$ 也有标准正态极限。这证明 (3)。带号 $h$ 再取非负包络。

同一计算在 $a_C\le L/2$ 上也给
$$
            \sum_{C:\,a_C\le L/2}
                   (H a_C)^2\operatorname{sech}^2(H a_C)
                                  \ \longrightarrow\ 0
                                    \quad\text{依概率}.
$$
对其余块，若 $\sqrt\delta L$ 和 $\sqrt\delta|H|$ 均在固定正上下界之间，则 $|H|a_C\gtrsim\delta^{-1}$ 且 $a_C>L/2$ 的块数有固定上界，故同一结论对全部原块成立。这个空档限制还没有排除原块处于两端的情形。

## 异色的真交量也用原单位

在两根不同实轴 $X,Y$ 上分别开边，用 [同色分离和异色真交 (1)](../reconnect/sign.md#两轴的独立符号)的记号
$$
       T(v)=\frac1{R^3 b_R}\sum_i v(i/R)X_iY_i
                        =\sum_{C,D} L_{CD}(v)\sigma_C\tau_D .
$$
$\tau_D$ 在这里是第二色的簇符号。对非负光滑紧支 $v$，有
$$
 \boxed{\begin{aligned}
      \sum_{(C,D)\ne(C_*,D_*)}L_{CD}(v)^2 &\longrightarrow 0
                         &&\text{全图开边},\\
      \sum_{C,D:\ \min(u_C(f),v_D(f))\le A\sqrt\delta} L_{CD}(v)^2
                    &\longrightarrow 0
                         &&\text{只开原最近邻边}.
 \end{aligned}}                                                       \tag{6}
$$
两式都是依概率的，没有再乘 $\delta^2$。第二式的 $v_D(f)$ 表第二色开块在 $f$ 上的磁权，与空间测试 $v$ 相区别。

令 $\mathcal B$ 给定两轴全部绝对值，写
$$
   x=X(f),\quad y=Y(f),\quad I=\int v p_f^2,\quad h=v p_f,\quad
      U=x(X(h)-m_h x),\quad V=y(Y(h)-m_h y).
$$
固定 $0<c_0<K<\infty$。在事件 $G$ 即 $\sqrt\delta\,|x|,\sqrt\delta\,|y|\in[c_0,K]$ 时，存在只依赖 $\mathcal B$ 的读数 $Q$ 使
$$
        \mathbb E\mathbf1_G
             \big|\operatorname{sgn}(xy)T(v)-Q\big|^2\longrightarrow0,
         \qquad |Q|\lesssim_{c_0,K,v}1/\delta .                    \tag{7}
$$
确实按固定 $\delta$ 的联合极限，上式要逼近的量是
$$
  \alpha\left(
     |xy| I+\frac{|y|}{|x|}U+\frac{|x|}{|y|}V+
                   \operatorname{sgn}(xy)\int v X^\perp Y^\perp
         \right).
$$
前三项是 $x^2,y^2,U,V$ 的函数。把前两自变量截到 $[c_0^2/\delta,K^2/\delta]$，后两自变量在 $\pm1/\delta$ 截断，所得函数的 Lipschitz 常数与 $\delta$ 无关，因根号比值对前两变量的导数是 $O_{c_0,K}(\delta)$。后两项截断在二阶均方的误差趋零，因 $\sqrt\delta\,U,\sqrt\delta\,V$ 各有统一固定高矩。故由 (1) 可把四个输入换成各自的后验预测。最后一项如 (5) 后的论证，用两份符号对齐的正交场近似，固定精度时可取有界连续函数，精度依次提高时令截断高度至多 $1/\delta$。这就给出 (7)。具体在格点上，先对实际的 $T(v)$ 与前三项之差使用固定 $\delta$ 的联合收敛，$G$ 的边界在极限中零测，余项再按固定精度取有限窗逼近。全程也有 $\limsup_R\|T(v)\|_4\lesssim_v1/\delta$。

全图开边时，先限于两色最大开块的 $\sqrt\delta$ 倍质量都在 $[2c_0,K/2]$ 内，且其余质量平方和分别至多 $\delta$。由 (2) 及两色最大块极限，此限制的概率损失在 $c_0\downarrow0,K\uparrow\infty$ 时消失。在此限制下，给定开块后两个磁窗各自偏离最大块贡献多于 $c_0/\sqrt\delta$ 的概率至多为 $4\exp(-c_0^2/(2\delta^2))$，由独立等概符号的指数矩即得。余下时 $G$ 成立，且 $\operatorname{sgn}(xy)=\sigma_{C_*}\tau_{D_*}$。由 (7)、四阶矩及指数小概率，限在上述开块事件时
$$
      \mathbb E \mathbf1_{\rm 限制}
          \big|T(v)-Q\sigma_{C_*}\tau_{D_*}\big|^2\longrightarrow0.
$$
对独立符号取正交和即得 (6) 首行。

只开原边时，按上一节分别给出 $H_X=\tau x+\sqrt\tau Z'_X$、$H_Y=\tau y+\sqrt\tau Z'_Y$，新增噪声相互独立且独立于原图。先限在 $\sqrt\delta |H_X|,\sqrt\delta |H_Y|\in[2c_0,K/2]$ 上。除去概率 $O_{c_0,K}(e^{-c/\delta})$ 的噪声事件，$G$ 成立且 $\operatorname{sgn}(xy)=\operatorname{sgn}(H_X H_Y)$。故 (7) 同样使 $T(v)$ 给定两轴绝对值、原边表及两份 $H$ 后的条件方差在此限制下的一次均值趋零。

以 $t_C=|\tanh(H_X u_C(f))|,\ s_D=|\tanh(H_Y v_D(f))|$。此条件方差至少为
$$
  \begin{aligned}
     &\sum_C (1-t_C^2)\left(\sum_D L_{CD}(v)s_D\right)^2
         +\sum_{C,D}(1-t_C^2)(1-s_D^2) L_{CD}(v)^2\\
     &\hspace{30mm}\ge \sum_{C,D}(1-t_C^2) L_{CD}(v)^2.
  \end{aligned}
$$
第一步留第一色的一次项及两色的二次项，第二步用非负交量。在 $u_C(f)\le A\sqrt\delta$ 时，限制内 $1-t_C^2\ge\operatorname{sech}^2(AK)$。交换两色并放开限制，得到 (6) 次行。

## 全部大原块同时并入，另加独立边几乎不动

在同一份增边后的真实自旋上，先对最近邻边开边，再对秩一边独立开边。两类边允许平行，保留各自标号。每色把最近邻开块按 $u_C(f)>\sqrt\delta$ 分成大原块与其余块。以 $A_X$ 表第一色全部大原块的并，$A_Y$ 类似。取最大块仍按全图的 $f$ 权。则以趋于一的概率同时有 $A_X\subseteq C_*,\ A_Y\subseteq D_*$，还满足
$$
   \boxed{\begin{aligned}
    u_{C_*}(h)-u_{A_X}(h)&=o_{\Pr}(\sqrt\delta),\\
    L_{C_*D_*}(v)-L_{A_X A_Y}(v)&=o_{\Pr}(1).
   \end{aligned}}                                                     \tag{8}
$$
这里在点集上也用同一加权和，$h,v$ 可取任意固定非负光滑紧支测试。若在这份全图上按同一份真实自旋再独立开一批同窗正秩一边，总强度有固定上界，则包含原最大块的扩大块也满足 (8)。这只是对给定自旋的新增开边，不将自旋律换成再次增边后的 Gibbs 律。

先证同号及总质量。仍在只给出原边与 $H$ 的条件下工作，记 $a_C=u_C(f)$，$\mathcal L=\{C:a_C>\sqrt\delta\}$。在 $\sqrt\delta|H|\ge c_0>0$ 时，
$$
     \sum_{C\in\mathcal L}
       \Pr\{\sigma_C\ne\operatorname{sgn}H\mid\mathcal A,
                                            \text{原边},H\}
       \le C_{c_0}\sum_C (Ha_C)^2\operatorname{sech}^2(Ha_C).
$$
右端依概率趋零，先将并事件的概率截到一，再放开 $c_0$。故所有大原块同时同号的概率趋一。又
$$
 \begin{split}
    \sum_{C\notin\mathcal L} a_C t_C
        &\le |H|\sum_{C\notin\mathcal L}a_C^2=o_{\Pr}(\sqrt\delta),\\
    \sum_{C\in\mathcal L}a_C(1-t_C)
        &\le \frac{C_{c_0}}{|H|}\sum_C
                     (H a_C)^2\operatorname{sech}^2(Ha_C)
                    =o_{\Pr}(\sqrt\delta)
 \end{split}
$$
第二行同样先限 $\sqrt\delta |H|\ge c_0$。所以 $U=\sum_{C\in\mathcal L}a_C=L+o_{\Pr}(\sqrt\delta)$，$\sqrt\delta U$ 依分布趋于标准正态的绝对值。

改给出该色绝对值和两份边表，不再给出 $H$。若大原块分属至少两个全图开块，给定这些资料时其同时同号的概率至多 $1/2$。因此它们以趋于一的概率属于同一个全图块。再由 (2) 及 $U$ 的下尾界，此块必以趋于一的概率是最大块。这一论证没有把已经给定 $H$ 的符号当作独立公正符号。

最后对任一小原块 $C$，给定全部真实自旋和原边，估计它经新增边到达任一大原块的概率 $p_C$。两枚不同原块 $C,D$ 之间的开边概率至多为 $b_0 a_C a_D$，$b_0$ 是固定常数，包括额外独立边也成立。这是将秩一耦合的开边概率用其指数参数逐点上界，再在两原块间求和。不同无序原块对用不交的边。对到达大原块以前的简单路径作并界，令 $S=\sum_{C\notin\mathcal L}a_C^2$，则在 $b_0 S<1/2$ 时
$$
     p_C\le b_0 a_C U\sum_{l\ge0}(b_0 S)^l,\qquad
       \sum_{C\notin\mathcal L} p_C^2
                    \le4 b_0^2 U^2 S=o_{\Pr}(1).
$$
最后一步用 (3) 和 $U=O_{\Pr}(\delta^{-1/2})$。由 (3) 在 $h$ 上的结论及 Cauchy，小原块接入后的 $h$ 质量的条件期望为 $o_{\Pr}(\sqrt\delta)$。由条件 Markov 截到一并平均，即得 (8) 首行。

对两色交量，若两边都是小原块，给定真实自旋及两色原边后，两个接入事件独立，用 (6) 及两色的 $\sum p_C^2$ 即够。若一小一大，不能直接对大原块的个数使用 Cauchy。改为第一色只给原边，第二色给出全部开边。此时
$$
          \sum_{C\notin\mathcal L,\ D\text{ 为第二色全图块}}
                    L_{CD}(v)^2=o_{\Pr}(1).                         \tag{9}
$$
确实在 (6) 的后一个证明中只对第一色给 $H_X$，第二色保留全图独立公正符号。在第二色使用 (6) 前一证明的最大块及其余平方和限制。预测 $T(v)$ 时将 (7) 的 $Q$ 乘 $\operatorname{sgn}(H_X)\tau_{D_*}$，可多给出第二色最大块符号，或直接对两色符号作正交展开。每个第一色中心化符号乘任一第二色符号的系数仍为 $L_{CD}(v)$。故误差至少付 $\sum_{C,D}(1-t_C^2)L_{CD}(v)^2$，由同一截断给出 (9)。现在给定真实自旋、第一色原边和第二色全图边，第一色小原块接到任一大原块后与第二色原最大块的新增交量，其条件期望至多
$$
              \sum_{C\notin\mathcal L} p_C L_{C D_*}(v)
                             =o_{\Pr}(1).
$$
交换颜色即覆盖另一次序。以趋于一的概率 $A_Y\subseteq D_*$，故一小一大的贡献均已控制。使用额外边时第二色的原最大块仍取额外边加入以前者，额外边让两边小原块同时接入的部分已经用两小情形控制。这就证明了 (8)。
