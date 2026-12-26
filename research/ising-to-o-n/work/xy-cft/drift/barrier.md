# 普通桥的分离切口给真二荷逐点对数下界

**研究推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$。沿用[逐腿反射](../../large-charge/pointmirror.md)的 $C,G,K,g,k$ 及最大范数。记 $b_R=\sqrt{k(R)}$，本页 $b$ 始终是**真轴值**。有固定 $A<\infty$ 使
$$
       \boxed{\qquad b_R\ \gtrsim\
                        R^{-2}\log^{-A}(2R)\qquad(R\ge1).\qquad}      \tag{1}
$$
不要求任何增长纪录或相对倍增。与[各荷下界 (11)](../../infrared/sector.md#全部荷的逐点下界)相比，省至一个对数幂。

## 互离标记

取 $m\ge1$，$R$ 为正整数，$h=8R$，$M=\lceil C_*(m+2)^4\rceil$，$D=Mh$。在任意有限自由削弱图上用[有限普通桥](../../large-charge/finitebridge.md)及其访问次数 $L_x$。若 $m$ 个标记 $x_i$、两端 $u,v$ 两两间距至少 $D$，有
$$
       \int\prod_i L_{x_i}\,d\mu_{uv}
                     \le (Cm)^{Cm}\,g(h)b_R^m .                    \tag{2}
$$
用[有源次数 (5)](../../large-charge/finitebridge.md#在最长边断开欧拉路)的异色切口，只需在全格证明
$$
      C\big(\sigma u+\tau v+\textstyle\sum_i 2\sigma_i x_i\big)
               \le (Cm)^{Cm} U b_R^m,\qquad U=g(h),
$$
每个符号任取 $\pm1$。

要点是把[偶极展开](../../large-charge/eulermoment.md#辅助偶极与最终留下的配对)里所有辅助腿长度统一取 $h$。所有双荷都是长距中心。辅助点为 $x_i+h e_1$。不同中心的普通配对至多 $C U/M$，由[逐点预测](../../continuity/prediction.md#逐点的尺度比较)，本地一对恰为 $U$。因此任意子表短偶极的乘积下界为 $U^{\#\text{偶极}}/2$，直接用所引偶极展开 (6)。交换及其分支跟踪原样使用。普通腿各赋权 $\sqrt U$，双荷各赋权 $b_R$。这里只需以下两条比较。

* 在单个双荷的结尾，其两伙伴到它的距离都至少 $h$，故
  $C(2x_i-p-q)\lesssim U b_R$，由[逐腿反射 (1)](../../large-charge/pointmirror.md)。伙伴同点也允许。
* 两枚异号双荷各带自己的辅助腿时，四个位置的各对距离也至少 $h$，由同文 (2)，整个六腿矩至多 $C U b_R^2$。

这样每次交换添加的普通腿权被本次偶极分母精确抵消，不用改变真二荷的求值半径。常数的阶数同[欧拉路计数](../../large-charge/eulermoment.md#按欧拉路支付分母)。具体说每次主交换至少消去一枚双荷，所需的选择数为 $O(m)$，第二份关联中抽走至多两枚双荷及伙伴的选择数是 $m$ 的固定次幂。其余普通标签为至多 $m+2$ 枚未动偶极及有界多根腿。打断 $j$ 枚偶极的普通配对数至多 $(m+2)^j (j+C)^{C}$，至少 $(j-C)_+$ 对多付 $C/M$，未打断者各用精确的 $U$。求和后每次只付多项式。主项终止时余下 $O(m)$ 枚普通标签直接按阶乘计数。于是总计至多 $(Cm)^{Cm}$，即得 (2)。

## 必经层

取 $u=0,\ v=(2m+2)D e_1$，在第 $j=1,\ldots,m$ 个壳
$$
               S_j=\{x:(2j-1)D\le |x|_\infty<2jD\}
$$
内标记。每条普通桥在每个壳都至少经过 $D$ 个不同点，且任一壳各取一点时均符合 (2)。故
$$
   D^m G^\Lambda(0,v)
       \le\int\prod_{j=1}^m\sum_{x\in S_j} L_x\,d\mu_{0v}
       \le (Cm)^{Cm} U b_R^m (mD)^{3m}.
$$
有限盒穷竭后 $G^\Lambda(0,v)\to g((2m+2)D)$。由于 $D\lesssim(m+2)^4R$，得到任意整数 $m\ge1$ 同时可用的比较
$$
    R^2 b_R\gtrsim (Cm)^{-C}
         \left(\frac{g((2m+2)D)}{g(8R)}\right)^{1/m}.                \tag{3}
$$
以 $m=\lceil\log(2R)\rceil$ 代入，用 [普通逐点下界](../axis/strict.md)及 $g(8R)\le1$，括号开根后有固定正下界。这就证明 (1)。在普通核固定倍数可比处，(3) 取 $m=1$ 就没有对数损失。
