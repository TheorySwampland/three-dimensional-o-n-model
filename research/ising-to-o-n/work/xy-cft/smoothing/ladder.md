# 内外硬端最优一致指数的相邻约束

**条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限](../normalization.md)与[标准柱曲率界](../../os/vector/twist.md#把三维环带压到一个标准柱体)。写 $W_k(s,R)$ 为小盒 $Q_s$ 和外沿 $\partial Q_R$ 各锁成一个自由角后的第 $k$ 次角差谐波，$1\le s<R$。取
$$
       \lambda_k=\sup\{\sigma\ge0:\ W_k(s,R)\le C_\sigma(s/R)^\sigma
                               \text{ 对所有 }1\le s<R\},\quad
          h=\Delta,\quad d=D_2 .
$$
由[小接线](pin.md)、[二端系数比](../../os/terminal.md#两个方向的比较)及[一、二荷](../crown.md)的全正比较，
$$
         1/2<\lambda_1\le h,\qquad
              2\lambda_1\le\lambda_2\le d .
$$
事实上 $m_k(R)\le m_k(s)W_k(s,R)$，见[转角传递 (2)](../wire.md#两张角表的共同转角)。$m_k(s)$ 表中心第 $k$ 谐波在半径 $s$ 外全正时的均值。记 $u_k(r)>0$ 为全格轴向 $k$ 荷二点的平方根，$k=1,2$ 时有 $m_k(r)\asymp u_k(r)$，且 $u_k$ 正规变化指数为 $-d_k$，$d_1=h,\ d_2=d$。另置 $\lambda_0=0$。

有如下两项必要条件，
$$
 \boxed{\begin{aligned}
   \lambda_1<h &\quad\Longrightarrow\quad
                              \lambda_2\le\lambda_1+h,\\
   \lambda_2<d &\quad\Longrightarrow\quad
      \lambda_3\le d+\lambda_2-\lambda_1+
                    \frac{(\lambda_2-2\lambda_1)(d-\lambda_2)}
                         {2\lambda_1}.
       \end{aligned}}                                               \tag{1}
$$
又有 $\lambda_k/k\to\infty$。特别，若 $\lambda_2\ge2h$，则 $\lambda_1=h$。若 $\lambda_3\ge2d-\lambda_1$，则 $\lambda_2=d$，继而 $\lambda_1=h$。确实 $d<3/2<4\lambda_1$，见[二荷严格上端](../endpoint/coincidence.md)。这里尚无所需的第三荷下界。[小半径的次幂替换](exchange.md)不直接给一致指数。

## 在同一张图用两枚普通荷

取 $k=1,2$。下文 $s,r,t,R$ 依次相差至少 $100$ 倍。用 $A,B$ 表分别把小盒 $Q_s$、大外沿 $\partial Q_R$ 接线后的两个点。外沿外面可舍弃，等价于在全格锁定这两组角。写 $C$ 为接线图的复荷矩，取 $o=r e_1,z=t e_1$。为缩短记号，令 $V_j(a,b)=W_j(4a,\lfloor b/4\rfloor)$。在[一次差荷翻转 (1)](../surface/determinant.md#一次差荷翻转)取 $T=kA,Q=kB,H=ko,J=kz$，即有
$$
 \begin{split}
    W_k(s,R) C(ko-kz)
       \le{}& C(ko-kB)C(kA-kz)\\
          &+ k^2 W_{k-1}(s,R) C(A+ko-kz-B).
 \end{split}                                                        \tag{2}
$$
按 Ginibre 可加锁角边，故 $C(ko-kz)\gtrsim u_k(t)^2$。用圆周谐波的条件模上界，
$$
 \begin{aligned}
   C(kA-kz)&\lesssim u_k(t)V_k(s,t),\\
   C(A+ko-kz-B)&\lesssim u_k(r)u_k(t)
                    V_1(s,r)V_{k+1}(r,t)V_1(t,R).
 \end{aligned}                                                      \tag{3}
$$
为第二式，先给定 $\partial Q_{4r}$，内端 $A$ 的谐波用 $\partial Q_{\lfloor r/4\rfloor}$ 预测，$o$ 的用自己的半径 $\lfloor r/4\rfloor$ 盒预测，两者在给出相应盒界后条件独立。故在 $\partial Q_{4r}$ 得到模至多 $C u_k(r)V_1(s,r)$、荷为 $k+1$ 的函数。把它预测到 $\partial Q_{\lfloor t/4\rfloor}$，用[轨道估计 (2)](../wire.md#两张角表的共同转角)付 $V_{k+1}(r,t)$。在 $\partial Q_{4t}$ 内另给 $z$ 自己的 $\lfloor t/4\rfloor$ 盒界，它贡献 $C u_k(t)$。由于净荷回到一，最后只需付 $V_1(t,R)$。第一式同理，只用一段。各 $V$ 的端部都留了余量。

## 恢复小盒的费用

有
$$
 C(ko-kB)\lesssim u_k(R)
          +u_k(r)V_1(s,r)^2 V_k(r,R).                             \tag{4}
$$
先放开 $A$，第一项由 $o$ 至外沿的距离及全正比较。为估计差，设 $D$ 为保留 $A$ 的接线且用其原概率归一化的权，硬锁可先用有限星形边再取极限。另锁 $B$ 后需用相应的概率重新归一化，下文直接以只锁 $B$ 的图为基准，令 $D$ 在该图中均值一。对 $\mathcal F$ 取 $Q_{\lfloor r/4\rfloor}$ 内部以外的自旋，按[共同自由角密度比较 (3)](../stress/hole.md#自由角的接线)及曲率与角差一荷可比，
$$
       E|E[D-1\mid\mathcal F]|\lesssim V_1(s,r)^2 .
$$
锁定 $B$ 不妨碍该比较，因为把读数端全钉时 $B$ 本来就属于这一端。记 $\mathcal H$ 为 $\partial Q_{4r}$ 上的自旋信息。把 $o$ 处的 $k$ 荷先预测到自己的半径 $\lfloor r/4\rfloor$ 盒界，模至多 $C u_k(r)$，且这座小盒与 $Q_{\lfloor r/4\rfloor}$ 分离。于是
$$
            E\left| E[(D-1)z_o^k\mid\mathcal H]\right|
                               \lesssim u_k(r)V_1(s,r)^2.
$$
内层条件均值带荷 $k$，再给定外沿角，按轨道估计保留其一阶绝对值而多得 $V_k(r,R)$，即证 (4)。

## 选择中间尺度

令 $\theta=\lambda_1,\ \nu=\lambda_k,\ a=\lambda_{k-1}$，$b$ 取任意小于 $\lambda_{k+1}$ 的正数。若 $\nu<d_k$，则由 (2)–(4) 有
$$
                  b\le d_k+\nu-a+
                        \frac{(\nu-a-\theta)(d_k-\nu)}{2\theta}.    \tag{5}
$$
确实，写 $M=R/s$，$r\asymp s M^p,\ t\asymp s M^q$，$0<p<q<1$。将 (2) 除以 $u_k(t)^2$ 后，右边三项均有 $C_\epsilon M^{-\xi+\epsilon}$ 上界，任意固定 $\epsilon>0$，三个 $\xi$ 依次为
$$
 \begin{aligned}
    &d_k(1-q)+\nu q,\\
    &\nu+2\theta p-(d_k-\nu)(q-p),\\
    &a+\theta+(b-d_k-\theta)(q-p).
 \end{aligned}
$$
这里用正规变化的幂次比较，$\lambda$ 的上确界本身不必实现。若 (5) 失败，先让 $q$ 接近一，再让 $q-p$ 从下方接近
$2\theta/(2\theta+d_k-\nu)$，三项可同时严格超过 $\nu$。这与最优一致指数矛盾。令 $b\uparrow\lambda_{k+1}$ 得 (1)。

最后在固定倍率 $s,2s$ 用角差配分的[独立整数步表示](../../os/terminal.md#两个方向的比较)。步数中非零者的总平均由柱曲率界不超过 $C$，全零概率至少 $e^{-2C}$。故 $W_k(s,2s)\le e^{2C} C^k/k!$，再用[接线串联 (3)](../wire.md#两张角表的共同转角)逐级相乘即得 $\lambda_k/k\to\infty$。这个结论单独不排除 (1) 中的两种损失。
