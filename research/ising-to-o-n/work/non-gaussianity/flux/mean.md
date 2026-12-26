# 薄带角流的一次矩估计

**研究推导，待复核。** 取[两张镜面的局部余项 (5)](stripe.md#用零积分截面留下局部余项)，仍是三维最近邻、零场、固定有限 $N\ge3$ 在偶周期磁化率端点的周期极限。镜位 $a$ 独立于箭头，取固定光滑概率密度，支在 $(1/30,1/15)^2$ 内。$\mathbb P$ 同时计镜位和真空箭头，后者已经取体积极限。右侧用无色真空圈，记
$$
   Y_s=\left(\sum_\gamma N_{s,0}(\gamma)^2\right)^{1/2},
            \qquad D_s^{\rm vol}(t)=
                       \mathbb E_0\min(t,Y_s^2/t).
$$
$N_{s,0}$ 计同一圈在 $Q_s$ 与 $Q_{4s}$ 外的一向完整交替数。以下的 $s$ 只取二次幂。

## 定理

无须磁场假设。对充分大的 $R$、任意 $K\ge1$，有
$$
 \boxed{\quad
 K\,\mathbb P\{|U_R|>K\}
         \lesssim (K R^2)^{-1}
          +\liminf_{\rm vol}\sum_{1\le s\le R}
                             D_s^{\rm vol}\big(K(R/s)^2\big).
       \quad}                                                       \tag{1}
$$
常数与 $R,K$ 无关。由此，若四点 Wick 且磁质量在有界段内有无穷多个支撑点，则对每个 $1<p\le2$，
$$
 \boxed{\qquad
     \lim_R\liminf_{\rm vol}\sum_{s\le R}
            (s/R)^{2p-2}\mathbb E_0 Y_s^p
                          =\infty .
       \qquad}                                                      \tag{2}
$$
这里 $R$ 沿实现该磁极限的任意格距子列。并且即使取 $p=1$，对 $R=2^j$ 有不含对数损失的前缀估计
$$
     \boxed{\quad
       K\sum_{j_0\le j\le n}\mathbb P\{|U_{2^j}|>K\}
               \lesssim 1+
                  \liminf_{\rm vol}\sum_{k=0}^n\mathbb E_0 Y_{2^k} .
       \quad}                                                       \tag{3}
$$
$j_0$ 取充分大的固定值。(3) 同样不需要磁场假设。对每个固定 $R$，(1) 只按截断后的真空费用计入大值。

## 每条带只算二维体积

先固定 $a$，用[闭折线展开 (3)](stripe.md#闭折线和两种读数)。写 $q_s=R/s$，$T_s=K q_s^2$。把每个 $F_{s,c}^{ij}$ 和 $H_{s,c;R}$ 在模大于 $T_s$ 时改为零，分别记为 $F_{s,c}^{ij,*}$ 和 $H_{s,c;R}^*$。以 $Z$ 泛指这两类原读数，记
$$
              E_s=\max_Z\ \mathbb E_0\min(T_s,Z^2/T_s),
$$
只取所用 $|c|_\infty\le 3R$ 的中心。故
$$
      \Pr_0\{|Z|>T_s\}\le E_s/T_s,\qquad
                  \|Z^*\|_{2,0}^2\le T_s E_s .
$$
每层 $w_{s,c}\ne0$ 的中心数至多 $C q_s^2$。全部层发生更改的概率至多 $C K^{-1}\sum_s E_s$，无须它们独立。

用 $L_s$ 表截断后的 $s$ 层面积项之和，包括 $q_s^{-2}$、$w_{s,c}$ 和 $\partial_i b_j$。对现在的 $a$ 有
$$
                            \|L_s\|_{2,0}^2\lesssim K E_s .          \tag{4}
$$
事实上 $F^{ij,*}$ 保留原来的两种空间奇偶及箭头反向奇性。它的实自旋插入 $\mathrm i T_{F^{ij,*}}$ 在正比 $s$ 的充分大间隙处，反射范数至多为 $\sqrt{T_s E_s}$。两支撑互离时箭头二点与自旋二点只差负号。故[正间隙奇偶估计 (2)](../../ward/gap-parity.md#定理)给两中心 $c,d$ 的配对上界
$$
                C T_s E_s(1+|c-d|/s)^{-3},
$$
小距离直接用箭头 Cauchy。混合性由[临界选态](../../continuity/sphere.md)和[尾平凡性](../../continuity/glue.md)保证。在任何一条宽 $O(s)$ 的带内，此界的行和至多 $C T_s E_s$，因为在半径 $u s$ 内至多 $C u^2$ 个中心，$u\ge1$。乘中心数和 $q_s^{-4}$ 即得 (4)。同样的结论允许把 $w_{s,c}$ 换成任意一致有界的确定权，只要支在一条或两条这样的带内。

对 $q_s^{-3} H_{s,c;R}^*$ 所成的余项 $M_s$，只用箭头奇性和[正间隙的一般界](../../continuity/prediction.md#结论)。行和改成 $C q_s T_s E_s$，所以
$$
           \|M_s\|_{2,0}^2\lesssim K q_s^{-1} E_s,\qquad
        \left\|\sum_s M_s\right\|_{2,0}^2\lesssim K\sum_s E_s .
$$
最后用 $\sum_s q_s^{-1}\lesssim1$。处处只用不交支撑的反射平方。

## 镜位变量给出层间衰减

令 $a$ 变动。把 $L_s$ 按
$$
         w_{s,c}=\rho_{1,s,c}+\rho_{2,s,c}
                                -\rho_{1,s,c}\rho_{2,s,c}
$$
拆成三项 $L_s^\alpha$。每项选其中一枚 $\rho_{i,s,c}$。因 $\int\rho=0$，它有固定光滑紧支的原函数。用原函数替换这枚 $\rho$ 得到 $\widetilde L_s^\alpha$，有
$$
             L_s^\alpha=-q_s^{-1}\partial_{a_i}\widetilde L_s^\alpha .
$$
取 $s\le l$。用 (4) 同时估计 $\widetilde L_s^\alpha,L_l$ 和 $q_l^{-1}\partial_{a_i} L_l$，它们的系数仍满足同一带条件。向另一层和光滑密度分部积分得
$$
             |\mathbb E L_s L_l|
                     \lesssim K (s/l)\sqrt{E_s E_l}.
$$
取整的格点镜面只在证明[允许消去](stripe.md#用零积分截面留下局部余项)时使用，(5) 的权本身按实参数光滑变动，截断也与 $a$ 无关。按二进差求和得
$$
                      \mathbb E\Big|\sum_s L_s\Big|^2
                                  \lesssim K\sum_s E_s .
$$
这一段不要求小格盒与大格盒互离，也未假定两层的箭头近独立。

## 合并与取限次序

对截断后的两份平方界用 Chebyshev，加上曾更改的概率，得
$$
      K\,\Pr\{|U_R|>K\}
       \lesssim \mathbb E_0\min(K,|P_{s_*}|^2/K)+\sum_{s<s_*} E_s .
$$
由[逐圈赋向的 (4)](stripe.md#闭折线和两种读数)，最粗层只需 $D_{s_*}^{\rm vol}(K)$，每个 $E_s$ 只需 $D_s^{\rm vol}(T_s)+D_{2s}^{\rm vol}(T_s)$，$s=1$ 另加 $1/(K R^2)$。取体积下极限可以放在全部求和之后。$T_s/T_{2s}=4$，$T_{s_*}/K$ 有固定上界。改变 $t$ 为固定倍数只需把 $D_s^{\rm vol}(t)$ 放大固定倍数。于是得到 (1)。

对 $1<p\le2$，有
$$
          \min(t,y^2/t)\le t^{1-p} y^p .
$$
若 (2) 有有界子列，(1) 给该列 $\Pr\{|U_R|>K\}\lesssim K^{-p}$。对固定充分大的 $K$ 即与[有限角的反集中 (1)](stripe.md#可以同时减去的读数)冲突。若每层只给弱 $L^p$，$1<p<2$，可在 (2) 中把 $\mathbb E_0 Y_s^p$ 改为 $\sup_{u>0} u^p\Pr_0(Y_s>u)$，因为
$$
               D_s^{\rm vol}(t)=\frac2t\int_0^t u\Pr_0(Y_s>u)\,du .
$$

对 (1) 按 $R=2^j$ 相加，仍将全部体积下极限放在和之后。在同一固定有限图，对每个 $y\ge0$ 有
$$
           \sum_{j\ge k}
             \min\left(K4^{j-k},\,y^2/(K4^{j-k})\right)\le C y .
$$
小于等于 $y$ 的第一项和大于 $y$ 时的第二项各按几何级数求和即可。逐表代入 $y=Y_{2^k}$，得 (3)。此处先固定有限 $n$ 取体积，不用不同图之间给定圈的共同接合。
