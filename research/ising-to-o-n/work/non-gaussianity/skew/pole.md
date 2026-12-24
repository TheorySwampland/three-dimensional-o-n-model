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
