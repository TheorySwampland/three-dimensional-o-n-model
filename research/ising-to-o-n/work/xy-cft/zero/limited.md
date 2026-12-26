# 单圈时间的选择把外部费用放宽到有界

**条件定理，研究推导待复核。** 沿用[补回外部半径](exterior.md)的 $V=Q_{LR}$、$N=|V|$、$Y=\mathbf1_V$、$G,X_R,B_R$。取 $\beta_\chi$ 全格自由态的四点 Wick 子列。假定
$$
            \sup_R X_R B_R<\infty,\qquad
            \sup_R\frac1{R^3}\sum_{j\in Q_{M R}}
                   (G(j)/a_R)^2<\infty\qquad(M<\infty).             \tag{1}
$$
实际二点的平方可有接触项。

令 $D$ 为包含 $[-L,L]^3$ 的固定立方盒，$D_R=R D\cap\mathbb Z^3$，$U\subset V$。取 $T$ 使 $\operatorname{dist}(U,T^c)\ge cR$。$G_{D_R\setminus T}$ 指**实际有限自由图**的二点，按零延拓。对任意 $0\le f\le Y$ 及有号 $|b|\le\mathbf1_U$，
$$
     \boxed{\quad
        G_{D_R\setminus T}(f,f)
                  \le G(f-b,f-b)+o(N X_R).
               \quad}                                               \tag{2}
$$
误差对这些表及点集一致。与[外部费用趋零的比较](exterior.md#有号预测)相比，(2) 只在最后的确定删图一侧多截到固定大盒。可在取格距极限后另行送盒宽趋于无穷。这里不对任意复杂孔断言这个极限与先取全格一致。

## 大圈不选，小圈只估总量

取[有向删圈预解式](../current/flow.md#正势的预解式)中的 $v=\mathbf1_U$ 和停行规则。在足够大的有限自由盒上抽初态 $\alpha$ 圈和时间。按[在初态上提议](../current/flow.md#只在原图估计出界)的构造，固定 $s>0$，到时刻 $s$ 为止在每枚原圈 $\Gamma$ 上的提议数，给定初表后为独立的 Poisson 数，均值为 $2s\,l_\Gamma(U)$。其中 $l_\Gamma(A)$ 是原圈在 $A$ 的时间和除以 $X_R$，沿用[小时间圈](light.md)的记号。实际删除还要扣除已停的根和已删的部分，故这里只以上述提议作上盖。余份的提议只改变 $U$ 内半径。

给定任意 $\epsilon>0$，按[小时间圈的交叉估计 (2)](light.md)取 $\delta,B,\eta$，使用两片 $U$ 和 $D_R\setminus T$。至少以概率 $\eta$，初表同时满足
$$
         \sum_{l_\Gamma>\delta}l_\Gamma\le B/\delta,\qquad
         \sum_{l_\Gamma\le\delta}l_\Gamma(U)l_\Gamma(D_R\setminus T)
                        \le\epsilon .
$$
第一条用 $l_\Gamma=l_\Gamma(D_R)$。在任一这样的表上，没有提议落在大圈的条件概率至少为 $e^{-2sB/\delta}$。另一方面，所有收到过提议的小圈在 $D_R\setminus T$ 的未归一总时间，条件均值至多 $2s\epsilon X_R$。它只取决于小圈提议，给定初表后与大圈是否被提议独立。故
$$
         \Pr\left\{
             \sum_{j\in D_R\setminus T}(1-p_j(s)^2)
                      \le4s\epsilon X_R\right\}
                \ge \frac{\eta}2 e^{-2s B/\delta}.                  \tag{3}
$$
这个概率下界可以很小，但在固定 $s,\epsilon$ 时与 $R$ 无关。没有在已禁止大圈的条件律上使用行方差公式。

## 读取确定上界

[逐样本 Ginibre 下界](../current/background.md#状态和结论)给 $K_s(f,f)\ge G_{D_R\setminus T,p(s)}(f,f)$。(3) 的事件上，按[有孔图的总删量](sparse.md)及[窗端补偿](exterior.md#两图与有向核)，
$$
           \frac{K_s(f,f)}{NX_R}
               \ge\frac{G_{D_R\setminus T}(f,f)}{NX_R}
                     -C s\epsilon X_R B_R .
$$
具体地，先把剩余磁腿的半径因子补回，费用至多 $C N^{-1}\sum_{j\in D_R\setminus T}(1-p_j^2)$，再将删去总边强用同一和的常数倍控制。因为 $N B_R$ 有正下界，第一笔可合入第二笔。

(1) 由 Cauchy 给二点无接触，故未条件化的 $K_s(f,f)/(NX_R)$ 依概率接近 $f^\mathsf T A(I+s v A)^{-1} f/N$，$A=G|_{V\times V}/X_R$。用 (3) 和 (1)，固定 $s,\epsilon$ 后，(2) 左侧除以 $NX_R$ 至多为这个确定数加 $C_s\epsilon+o_{s,\epsilon}(1)$。按[确定预解式的配方](../current/flow.md#只在原图估计出界)可将确定数换成 $G(f-b,f-b)/(NX_R)+1/s$。依次送格距趋零、$\epsilon\downarrow0$、$s\to\infty$ 即得 (2)。初始有限盒可取到使 $V$ 内全部二点及所用四点逼近全格，因而配方、行逼近与 (3) 可在同一列上使用。
