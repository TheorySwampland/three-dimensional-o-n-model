# 全部实色路在许多盒上的时间

**原格推导，待复核。** 三维最近邻临界自由 XY，假设[非零全格距磁极限 W](../normalization.md)。依赖[齐次一次、二次混合场的定标](../surplus/turn.md#加回一次场)。记 $a_s^2=g_s,b_s^2$ 为零场同距一荷、二荷点积，$h_s=(s^3a_s)^{-1}$，$\Gamma_s=s^3b_s$。$b_s$ 的衰减指数 $D_2<3/2$。本页用实际开路和闭圈，不用和差角图。

在有限自由原格子图上，普通边可任意削弱，施同向非负一次场 $h$。允许任意预先指定的振幅 $p_i\in[0,1]$，普通边、场、读数均计入振幅。按[实色路的时间分配](path.md#在一个标记切开)，取一次场端之间的全部开路 $\gamma$，以及所有无场端闭圈 $\ell$。每点将平方振幅按参数均为一的 Dirichlet 律分给当地各次接合及一份余量。对格盒 $B$，记每条路的总份额为 $T_B^\gamma,T_B^\ell$，并置
$$
      A_B=\sum_\gamma T_B^\gamma,\qquad
      H_B=\left(\sum_\ell (T_B^\ell)^2\right)^{1/2}.
$$
两者均计入重访。令 $\mathcal B$ 为任意 $n$ 个互不相交的格盒，边长均为 $s$。以下两种条件任选其一。

* 所有点有 $0\le h_i\le C_0 h_s$。置 $F=0$。
* 全部格盒在 $Q_R$ 内，$h_i\le C_0 h_s$ 于 $Q_{4R}$，在外部任意。置 $F=\mathcal T_R$，即[标准柱的相对角曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)。

则对任意 $2<p<3/D_2$，有 $c,C>0$ 使
$$
  \boxed{\qquad
       E\exp\left(c\sum_{B\in\mathcal B}
                      \left(\frac{A_B+H_B}{\Gamma_s}\right)^p\right)
           \le \exp(Cn+CF).
     \qquad}                                                       \tag{1}
$$
常数可依赖 $p,C_0$。不需盒间距，不要求盒内原格完整。第二种条件允许先在所用有限区域外给任意大有限纵场，取硬化上极限。对只有一条规定路时的带端权版本见末节。

## 任意支撑上的二次场增压

在本图额外加入 $V=\sum_i v_i p_i^2\cos2\theta_i,\ v_i\ge0$，第二种条件时支撑在 $Q_R$ 内。取 $q=p/(p-1)$，则
$$
                         3/(3-D_2)<q<2.
$$
有
$$
        \log\langle e^V\rangle_h
             \le C F+C s^{-3}\sum_i
                   [\Gamma_s v_i+(\Gamma_s v_i)^q].                \tag{2}
$$

先证无硬外端情形。沿 $v\wedge t$ 增场。对在 $t$ 处仍增长的点，二荷磁化由 Ginibre 增边、增场、补满振幅后至多为全格的 $U(C_0h_s,t)$。有限子图嵌入越来越大的自由图即可。由[混合场上界](../surplus/turn.md#加回一次场)及正规变化，
$$
             U(C_0h_s,t)\le C b_s[1+(t\Gamma_s)^{q-1}].
$$
确实 $t\le1/\Gamma_s$ 时直接成立，较大时按 $t\Gamma_l\asymp1$ 取 $l\lesssim s$，用 $h_s\lesssim h_l$ 和 $b_l/b_s\lesssim (\Gamma_s/\Gamma_l)^{q-1}$。这是 $q-1>D_2/(3-D_2)$ 的用处。有界 $l$ 或更大的 $t$ 用 $U\le1$ 即可。积分得到 (2)，其中一次项对无限多个很弱的非零剂量也按实际总和收费。

第二种条件将 $Q_{4R}$ 外的场统记为 $b$，其余场记作 $h^0$。记 $D(h^0,V)$ 为已有 $h^0,V$ 时加 $b$ 的对数增压。相对于只用 $h^0$ 的左边，(2) 只需多付
$$
                 D(h^0,V)-D(h^0,0).
$$
用[全正内端的比较](../arm/coarse.md#从混合压强到一臂)，在 $D(h^0,V)$ 中把 $Q_R$ 另加一次场送至硬化。由 Ginibre，$D$ 只增；硬化后 $V$ 化为常数消去。故差额至多是 $h^0$ 背景下内外两组一次场的混合压强。用[已有正背景的混合界](../risk/background.md)和[撤去额外场](../../lee/response.md)，至多为 $2\log 2$ 乘撤去 $h^0$ 后的两端横向贯穿。再增强两组场、补边，由[标准环柱比较](../../os/vector/twist.md#把三维环带压到一个标准柱体)至多 $C\mathcal T_R$。零振幅点可先不列为内端，最后连续取极限。这里没有把 $h^0$ 或 $b$ 本身的总强度加入右端。

## 读出所有开路和闭圈

给每条闭圈独立公平号 $\sigma_\ell$。在给定无色配对和各次接合的份额后，令
$$
              W_B=A_B+\sum_\ell \sigma_\ell T_B^\ell .
$$
有
$$
      E\exp\Big(\sum_B d_B W_B\Big)
       \le \left\langle\exp\Big(
           \sum_B\sum_{i\in B}d_B p_i^2\cos2\theta_i\Big)\right\rangle_h
                                                                    \tag{3}
$$
对所有实数 $d_B$ 均成立。确实场端将开路颜色固定为第一轴，闭圈各自在两轴间独立等概率选择。给定配对和颜色，点上的第一轴平方占比服从 $\operatorname{Beta}(k_X+1/2,k_Y+1/2)$，$k_X,k_Y$ 是两色接合数。由给定接合份额再把余量按两个参数 $1/2$ 独立拆分即可实现同一分布。因此二次谐波的盒和在给定这些份额和颜色后的均值就是 $W_B$。也可直接对角积分的偶次幂展开验证，见[条件符号](../antibubble/cycle.md#条件符号)。用 Jensen 即得 (3)。

固定无色配对和份额。由 $E_\sigma W_B^2=A_B^2+H_B^2$ 及 $E_\sigma W_B^4\le3(E_\sigma W_B^2)^2$ 得
$$
                     E_\sigma |W_B|\ge c(A_B+H_B).
$$
在所有盒上一起用 Jensen，并把每个绝对值按两种符号求和。按 (3) 和荷矩的 Fourier 非负性，每个符号表都可用全正号的右端上盖。置 $Z_B=(A_B+H_B)/\Gamma_s$，由 (2) 对任意确定性 $t_B\ge0$ 有
$$
          E\exp\left(c\sum_B t_B Z_B\right)
              \le\exp\left(Cn+CF+C\sum_B t_B^q\right).              \tag{4}
$$
这里各盒的闭圈号无需重新取样，一条闭圈可以经过许多盒。

令 $t_B$ 独立跑遍非负整数，以 $\exp[-2C\sum t_B^q]$ 加权求和，可放大 $C$ 到至少一。对 $z\ge0$，选最靠近 $(cz/(2Cq))^{1/(q-1)}$ 的非负整数，得到
$$
                    \sum_{t\ge0,\ t\in\mathbb Z} e^{ctz-2Ct^q}
                              \ge e^{c' z^p-C'} .
$$
于是 (4) 给出 (1)。

## 看图后选盒

以 $\mathcal T_R=T$ 为无界纪录，$s=\lfloor R/T^{1/3}\rfloor$。若 $n\lesssim T$，则对任意看过全部配对和份额再选的子族 $\mathcal D\subseteq\mathcal B$，$|\mathcal D|\le k$，有
$$
   E\sum_{B\in\mathcal D} Z_B^j
                 \le C T(k/T)^{1-j/p},\qquad 1\le j\le2 .          \tag{5}
$$
确实 (1) 先给 $\sum E Z_B^p\lesssim T$，再用两次 Hölder。特别 $k=o(T)$ 时，即使保留平方，所选各盒合计也为 $o(T)$。以至少 $1-e^{-cT}$ 的概率，(5) 的同一上界对给定样本的一切子族同时成立，去掉左侧期望并放大 $C$ 即可。若采用有界重叠的同尺度轴向立方盒族，可先分成有界多族不交盒。该结论不提供单条路径过盒后的时间下界。

## 一条指定的实路

仍在原有限图的实纵场中。对剂量 $v\ge0$，在一条实际路上写 $T_i$ 为在 $i$ 的份额，$p_i'^2=p_i^2-T_i$，并置
$$
       d=\sum_i v_i T_i,\qquad
       L=\log\langle e^V\rangle_{p,h}
             -\log\Big\langle e^{\sum_i v_i p_i'^2\cos2\theta_i}
                                               \Big\rangle_{p',h}.
$$
下标振幅的余图中角仍为单位角。这里 $0\le L\le\log\langle e^V\rangle_{p,h}$，前者由 Ginibre 在两图中同时从零加入 $v$，后者由 Jensen。用 $\mu_{ij}$ 表未加 $v$ 的真实横路，$\mu_{ih},\mu_{hh}$ 把相应端点以 $h$ 求和。**保留** $L$ 时有
$$
 \begin{aligned}
     \int e^{d-L}\,d\mu_{ih}
          &=m_i(h,v),\\
     \int e^{d-L}\,d\mu_{ij}
          &\le\langle X_iX_j\rangle_{h,v},\\
     \int e^{-d-L}\,d\mu_{ij}
          &=\langle Y_iY_j\rangle_{h,v},\\
     \tfrac12\int T_i e^{d-L}\,d\mu_{hh}
         +\int(e^d-e^{-d})e^{-L}\,d\mu_{ii}
          &=U_i(h,v).                                             \tag{6}
 \end{aligned}
$$
右边所有读数都带振幅，$U_i$ 带振幅平方。每一式对任意 $h,v$ 成立。

写 $v_i p_i^2\cos2\theta_i=2v_i X_i^2-v_i p_i^2$。在实配对中把二次项的两枚 $X$ 腿用一条短边相连。横路不能走这样的短边，纵路可以继续穿过它。沿已指定纵路删去所有这样的通过点，把每处短边两侧的接合并回原来的一段。反向在这条路的绝对时间上按次序选插入点，每枚系数 $2v_i$，两个 $X$ 腿的安放顺序付二，拆段的实色分母再付 $1/2$。重复经过同一点的各段按 Dirichlet 的时间分割求和，和[同一路上的多次切口](tilt.md#真路上的偶数枚切口)相同。指数分母消去各枚插入的标号排列，路上所有插入合计给 $e^{2d}$。未标出部分有正余图配分，除以全图配分后，除改权前已有的余图比以外还给 $e^{-d-L}$，其中 $-d$ 来自二次项的常数。故一条纵路给 $e^{d-L}$，一条横路给 $e^{-d-L}$。两条路同读时 $d$ 用相应时间相加，$L$ 只在最后计一次。

单枚 $X_i$ 必接实际场端。两枚 $X$ 可互连或分别接场，只留前者即第二行。两枚 $Y$ 必互连。最后用 $U_i=\langle X_i^2-Y_i^2\rangle$，同点纵路两枚外腿分别接场时，按[时间切口 (2)](path.md#在一个标记切开)合成一条有向的场端路，额外系数为 $T_i/2$。这些配对规则也涵盖零步路和重复访问。

例如若 $h\le C_0 h_s$ 在全图成立，$v$ 至多 $C_0/\Gamma_s$，支撑至多 $n s^3$ 个格点，则
$$
 \boxed{\begin{aligned}
      \int e^d\,d\mu_{ih}&\le C e^{Cn} a_s,\\
      \int e^d\,d\mu_{ij}&\le C e^{Cn} g_{\min(s,1\vee |i-j|_\infty)},\\
      \int T_i e^d\,d\mu_{hh}+\int \sinh(d)\,d\mu_{ii}
                            &\le C e^{Cn} b_s .
 \end{aligned}}                                                     \tag{7}
$$
由 (2) 去掉 $L$，再用[齐次混合场上界](../surplus/turn.md#加回一次场)即得第一、三行。第二行用 Ginibre 上盖于全格齐次混合场，再用[分盒一次磁化的熵界](entropy.md#相对熵)。在该证明中将纯二次场的相对熵上界换成 $|\Lambda|(h m+v U)\lesssim |\Lambda|/s^3$，原样得到 $l\le s$ 的点积上界。超过 $s$ 的距离按最大坐标中垂面反射 Cauchy，再用轴核随距离下降。$\langle X_iX_j\rangle$ 至多为点积，因为横向相关非负。

可在给定一个固定盒、允许看图后任取含此盒的 $n$ 盒连通集时仍得 (7) 型上界。采用边长 $s$ 规则分格和任意固定有限邻接，剂量在所选盒内上盖为 $C_0/\Gamma_s$。从指定盒作生成树的深度优先遍历，至多 $C_1^n$ 条编码，逐一求和只需放大 $C$。若允许任意多个盒，(6) 中保留 $L$ 的版本仍以齐次磁化单位为界。直接去掉 $L$ 时 (7) 有盒数代价，尚未给出整条路未补偿总时间的一致指数矩。
