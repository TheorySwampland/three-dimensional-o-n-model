# 用尚未处理位置的正权估计原始条件乘积

**有限表推导，待复核。** 接[互离壳递减权](amend.md#先放入非负上盖)和[局部误差](../adaptive/local.md)。目标是直接控制**原始真实律**下许多次不同条件的预测。这里只在有限表上运算，也适用于取条件时原角并未显示在分数中的情形。尚须比较各次的原始预测和下面改权后的预测。

## 剩余权的条件比较

在真实律 $P$ 上，给定递增记录 $F_1\subset\dots\subset F_m$ 及 $F_i$ 可读的非负量 $a_i$。允许相邻记录相同。设 $Z_1,\ldots,Z_m$ 分别可由 $F_1,\ldots,F_m$ 读出，$Z_{m+1}=1$，$Z_i\ge1$。若
$$
     (1+\lambda_i a_i) E[Z_{i+1}\mid F_i]\le c_i Z_i,
       \qquad \lambda_i>0,\quad c_i\ge1 ,
$$
其中 $c_i,\lambda_i$ 先取常数，则
$$
  \boxed{\qquad E\prod_{i=1}^m(1+\lambda_i a_i)
                   \le E Z_1\prod_{i=1}^m c_i . \qquad}            \tag{1}
$$
由后向前求条件平均即可，无需取小于一次的幂。$a_i$ 只在估算中使用，无须再把 $Z_i$ 送入双端分数。路径已预定时，可以对每条路径各取不同的 $Z_i$。任意子列的乘积都可增补其它位置的因子一。

先取给在同一份真实样本上的 $b_i\in[0,1]$。置
$$
      V_i=\prod_{j\ge i}(1+\lambda_j b_j),\qquad
       Z_i=E[V_i\mid F_i],\qquad
      \widetilde a_i=\frac{E[b_i V_{i+1}\mid F_i]}{E[V_{i+1}\mid F_i]} .
$$
则 $(1+\lambda_i\widetilde a_i) E[Z_{i+1}\mid F_i]=Z_i$。若已知
$$
              a_i\le M_i/\lambda_i + M_i\widetilde a_i ,
                                                                    \tag{2}
$$
可取 $c_i=1+M_i$。若有任意子集的真实坏事界
$$
             E\prod_{i\in J} b_i\le\prod_{i\in J}\epsilon_i ,
$$
则由展开 $V_1$ 得
$$
       E\prod_{i=1}^m a_i
              \le\prod_{i=1}^m(1+M_i)(\lambda_i^{-1}+\epsilon_i).
                                                                    \tag{3}
$$
例如 $H_i$ 是所跨报告带的宽度，$\epsilon_i=e^{-cH_i}$，$\lambda_i=e^{c H_i/2}$。则只需 (2) 的 $M_i\le e^{cH_i/4}$。这里的 $\widetilde a_i$ 只涉及**未来**的改权。该改权可以是未公开的角标记，不需要给已知报告更换私有核。结论仍可用于原来未改权的递推。反过来，[互斥预报](../adaptive/local.md#逐次增读不能只用上述矩)及[省略位置](../sixshell/gap.md)说明 (2) 需要额外输入。

## 不同副本间可以任意耦合

取固定 $K$。允许 $V_i(x^1,\ldots,x^K)\ge1$ 为任意非负函数，$V_{m+1}=1$。置
$$
   \mathcal V_i(\mu)=
      \sup\{E_\Gamma V_i:\,\Gamma\text{ 每个边缘均为 }\mu\},
      \qquad Z_i=\mathcal V_i(P(\cdot\mid F_i)).
$$
$\mathcal V_i$ 在概率单纯形上是凹函数，因为若干耦合的混合仍是相应混合边缘的耦合。因此只要对每次的 $\mu=P(\cdot\mid F_i)$ 有
$$
        (1+\lambda_i a_i)\mathcal V_{i+1}(\mu)
                       \le c_i \mathcal V_i(\mu),                 \tag{4}
$$
就可以在 (1) 里使用这些 $Z_i$，且 $E Z_1\le\mathcal V_1(P)$。例如若 $V_1\le\prod_{k=1}^K W(x^k)$，则 $\mathcal V_1(P)\le E_P W^K$。只须同一份真实样本的上盖。也可用给定权重的有限个不同 $W_k$，取相应 Hölder 指数。

以下给出适用于 (4) 的充分条件。设 $a_i\le M\mu(A_i)+M/\lambda_i$，其中 $A_i$ 是一件给定 $F_i$ 后只需在小块读出的真实坏事。要求 $V_i\ge V_{i+1}$。给定最优耦合 $\Gamma$，写 $X=(X^1,\ldots,X^K)\sim\Gamma$。另给 $L$ 个边缘也为 $\mu$ 的样本 $D^1,\ldots,D^L$，只要求 $\mathbf1_{A_i}(D^1)$ 独立于 $X$。
从 $X,D$ 里以预先指定的坐标次序取若干个 $K$ 元组 $X_1',\ldots,X_l'$，同一坐标可重用。若有
$$
      \lambda_i \mathbf1_{A_i}(D^1)V_{i+1}(X)
               \le C\max_{h\le l} V_i(X'_h)+E_0,
               \qquad E|E_0|\le C\mathcal V_i(\mu),              \tag{5}
$$
则对每个固定组合，其各边缘仍为 $\mu$。右侧以和代最大值再求期望即得 (4)，$c_i\le1+M+CM(l+1)$。因而在 (5) 中可以依整个探测后的资料选最有利的那一个组合，只要候选数有控制。不能将逐值选出的单一组合直接说成仍有正确边缘。

例如要从第 $k$ 份样本的某个小区域出发作[真实探测](../multiplication/uniform.md#多个初始外点逐棵计数)。给该区域取两份独立真实条件边缘，其一对应 $X^k$，另一对应 $D^1$，在余区耦合。要求每当这两个起点已知时，各自的剩余条件边缘保持不变。再按给定 $X^k$ 的原耦合条件律抽其它 $X^j$，不再读 $D^1$。则上面要求的独立性成立。若 $k$ 是在看完 $X$ 后选取，需另证独立性，不能沿用此步骤。

## 连通集正权的初始代价

设在有界度图上有 $m$ 个锚点，间隔 $r$，$r$ 充分大，每个半径 $r$ 的球只含固定数目的锚点。令 $\mathcal I_i$ 为下标至少 $i$ 的锚点集，$R_v(x)\in[0,1]$ 为原样本的局部误差。假设对下面需要的一个大固定 $B$ 有
$$
            E_P\exp(B\sum_{v\in T} R_v)\le e^{|T|}
$$
对所有固定顶点集 $T$ 成立。这是[局部试验](../relative/matched.md#先做一个有余量的局部试验)的小量取得充分小时，按有界度分色和多处删边所得的界。令
$$
 V_i=\exp\max_T\bigg\{
      L\sum_{v\in T}\max_{k\le K} R_v(x^k)
       -d |T| + p r |\mathcal I_i\cap T^{+r}|\bigg\} .
                                                                    \tag{6}
$$
$T^{+r}$ 是 $r$ 邻域。允许空集，每个连通分量须有至少 $r$ 个点，且其 $r$ 邻域含一枚 $\mathcal I_i$ 的锚点。显然 $V_{m+1}=1$ 且 $V_i\ge V_{i+1}$。$p$ 是每枚锚点分到的固定正数。

设半径 $r$ 球至多含 $C r^C$ 点。任一连通分量 $U$ 可用 $C(1+|U|/r)$ 个半径 $r$ 球覆盖，沿生成树往返走即可。另假设半径 $2r$ 的球也只含有界枚锚点。于是
$$
            r |\mathcal I_i\cap U^{+r}|\le C_* |U| .
$$
先固定 $p$，取 $d>C_*p+C_1$，$C_1$ 足够大。再取 $L$ 以及 $B\ge KL$。则对任意真边缘为 $P$ 的耦合，给定 $T$ 后 (6) 内的权取期望至多
$$
        e^{-(d-C_*p)|T|}
           E\prod_{k\le K}\exp(L\sum_{v\in T} R_v(x^k))
                      \le e^{-(C_1-1)|T|}.
$$
对每个连通分量 $U$，先定一枚锚点、在其 $r$ 邻域内定一顶点，再由该点起的 $2|U|$ 步走法枚举，故
$$
  \sum_U e^{-(C_1-1)|U|}\le C m e^{-c r}.
$$
对无交分量族求和，去掉不交限制，以指数级数上盖，即得 $\mathcal V_1(P)\le\exp(Cm e^{-cr})$。这证明在同一个大连通集靠近许多锚点时，(6) 的**初始**费用无需按接近的每枚锚点再算一次整棵树。

若 $\mathcal I_i$ 新增的锚点在 $V_{i+1}$ 的某个最优 $T$ 的 $r$ 邻域内，则 (6) 的比至少为 $e^{pr}$。若 $V_{i+1}$ 的最优集很远，且从新增锚点抽出的样本有一棵达到 (6) 门槛的局部坏树，替换一份副本时，须保证没有大量丢失旧最优集上的权。尤其不能用未带 $V_{i+1}$ 的算法性失败概率代替 (5) 中的 $E|E_0|$。以上尚未证明 (6) 满足完整的 (4)。
