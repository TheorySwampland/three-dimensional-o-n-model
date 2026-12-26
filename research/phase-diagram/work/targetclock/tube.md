# 稀疏实键与复键的多点权

研究推导，待复核。沿用[任意分量的真实改键](coarse.md)，$3/2<\rho<k<3$。各距离下截一。记
$$
 \Omega(l)=\max_{l\le r\le t}
                  \sqrt{D_lD_r B_l/B_r},\qquad
       D_l\le\Omega(l)\le D_t(t/l)^k ,
$$
最后一步用 $B_l/B_r\le(r/l)^\rho$ 以及 $\rho<k$。对边表 $v\ge0$ 及实表 $b$ 记
$$
 \begin{aligned}
   P(v)&=\max_{z\in E}\sum_{e\in F}v_e \Omega(|e-z|),\\
   Q(b)&=\sum_{e,e'\in F}|b_e b_{e'}|D_{|e-e'|}^2 .
 \end{aligned}
$$
边到点、边到边取端点间最小距离。令 $J=\beta_*+a+\mathrm i b$。存在与端数无关的 $c>0$ 使
$$
 \boxed{\quad
   P(|a|+b^2)+Q(b)\le c
      \ \Longrightarrow\
        Z(J)\ne0,\qquad |C_J(A)|\le C_n W(A)
                   \quad\text{对所有至多 $n$ 端的表 $A$}.
   \quad}                                                          \tag{1}
$$
这里平方及绝对值逐键取。在有限偶周期取充分大体积，或在周期极限上对这批有限键作局部重权，后一情形以相对配分代表 $Z$。特别在 $P(v)\le1,\ Q(v)\le1$ 时，取 $|J_e-\beta_*|\le c'v_e$ 即可。均匀表可取 $v_e=c_0/\sqrt{t^3 X_t}$。也可有更宽的实部，在整个 $|a_e|\le c_1/(t^3 D_t)$ 上同时允许 $|b_e|\le c_1/\sqrt{t^3X_t}$。

## 实改动的权

[真实改键](coarse.md)第一行仅需 $P(|a|)$ 小。该文 (2) 的 $U(l)$ 在逐键费用中可以换成 $\Omega(l)$。具体地，普通表的证明只用 $D_l$。在 (4) 中，唯一需重新看的是 $p<r/2$，根号内的 $B$ 比先保留，费用为
$$
       C\sqrt M\sqrt{D_p D_d B_p/B_r}
                     \le C\sqrt M\,\Omega(p)
$$
因 $d\ge r$。在 (5) 的 $V_x,V_y$ 中把 $(r/(p\wedge r))^\rho$ 和 $(s/(q\wedge s))^\rho$ 换回 $B_{p\wedge r}/B_r$ 和 $B_{q\wedge s}/B_s$，近 $x,y$ 的费用亦如上式。其它项仅需 $D_l$。将所有逐键积分按 $|a_e|$ 求和即可，轴向普通下界和分母均保留。由于 $\Omega(1)\ge D_1>0$，这个条件也使键强处于统一的正紧集。

## 虚方向的真空方差

写 $K=\beta_*+a$，$S_e$ 为边点积。由[两边能量的估计](coarse.md#从实窗口到全表导数)，
$$
     \operatorname{Var}_K\Big(\sum b_e S_e\Big)\lesssim Q(b).
$$
把 $\sum b_e S_e$ 减去其均值后用 $\cos x\ge1-x^2/2$，有
$$
                      |Z(J)|\ge \tfrac12 Z(K)
$$
只要 $c$ 足够小。对任何平衡表，配对展开的未归一系数非负，故
$$
             |Z(J)C_J(A)|\le Z(|J|)C_{|J|}(A).
$$
而 $0\le |J_e|-K_e\lesssim b_e^2$，$\sum b_e^2\lesssim Q(b)$。右边配分至多为 $C Z(K)$，且 $P(\big||J|-\beta_*\big|)\lesssim c$，实改动估计控制角矩。这证明 (1)。均匀半径用 $t^3 D_t^2\lesssim X_t$ 以及 $\sum l^2 D_l^2\lesssim X_t$。

## 混合导数

若实中心 $K$ 已满足 $P(|K-\beta_*|)\le c/2$，取 $P(v),Q(v)\le1$，任意 $m\ge1$ 和复方向 $h^1,\ldots,h^m$ 满足 $|h^j_e|\le v_e$，则
$$
      |\partial_{h^1}\cdots\partial_{h^m} C_K(A)|
                        \le C_n(Cm)^m W(A).
$$
对 $K+\sum_j u_j h^j$ 各用半径 $c'/m$ 的 Cauchy 式即可。$m=1$ 包括 $\sum v_e|\partial_{J_e} C_K(A)|$。更高阶给多线性算子界，没有将每个张量项分别取绝对值后求和。
