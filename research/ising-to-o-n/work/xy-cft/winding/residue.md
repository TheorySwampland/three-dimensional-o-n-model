# 逐输入的分解只需控制余项的总变差

**信息不等式，研究推导待复核。** 考察输入 $z$，输出 $A$ 和 $U$ 的两个概率核 $K_z,L_z$，可取标准 Borel 空间。下面不要求 $K_z$ 的正矩、负矩或连续性。尤其 $A$ 可为精确真角的读数。

## 假设及比较

给出概率参考 $\nu$，$K_z\ll\nu$ 的密度记为 $k_z$。给定有限维向量 $b=b(y)$、$g=g(z)$，使得
$$
 \begin{split}
      k_z(y)&=1+b(y)\cdot g(z)+r_z(y),\\
      \|b\|_{L^2(\nu)}&\le u,\qquad
      \sup_z\|r_z\|_{L^1(\nu)}\le\epsilon,\qquad
                             |b(y)\cdot g(z)|\le 1/4 .
 \end{split}                                                        \tag{1}
$$
最后一式在同一 $\nu$ 零集外使用。设 $g(z)=L_z f$，其中 $f$ 为 $U$ 上的向量值函数，$|f|\le B$。

任给先验 $\pi$ 和中心化 $s\in L^2(\pi)$，在该先验下取条件均值，则
$$
 \boxed{\qquad
       E|E[s(z)\mid A]|^2\le
          4B^2u^2 E|E[s(z)\mid U]|^2+14\epsilon E|s(z)|^2 .
       \qquad}                                                       \tag{2}
$$
对任意两个输入分布 $\pi',\pi$，有
$$
 \boxed{\qquad
    D(\pi' K\Vert\pi K)
      \le 4 B^2u^2 D(\pi' L\Vert\pi L)+14\epsilon D(\pi'\Vert\pi).
          \qquad}                                                   \tag{3}
$$
若 $\epsilon=0$，略去最后一项。故在任意历史给定之后，能用一枚概率 $4 B^2u^2$ 的 $U$ 和极少数情况下的精确输入支付 $A$ 的条件信息。概率之和至多一时，采用两种互斥的独立于输入的选择，未选时给空符号。

## 先删低密度的输出

置 $\bar k=\pi k$、$E=\{\bar k<1/2\}$。由 (1)，$\nu(E)\le4\epsilon$，故 $K_z(E)\le6\epsilon$ 对每个 $z$ 同时成立。在 $E$ 上直接用条件 Jensen，所得费用最多 $6\epsilon\,\pi s^2$。

在补集上，$\pi |r_z|\le \bar k+5/4\le (7/2)\bar k$。故
$$
 \begin{aligned}
 \int_{E^c}\frac{|\pi(sk)|^2}{\bar k}\,d\nu
   &\le 4 u^2|\pi(sg)|^2+
         2\int_{E^c}\frac{\pi(|r_z|)\,\pi(s^2 |r_z|)}{\bar k}\,d\nu\\
   &\le 4 B^2 u^2 E|E[s(z)\mid U]|^2+7\epsilon\,\pi s^2 .
 \end{aligned}
$$
第一行分开线性项和余项，第二行用了 $g=L f$ 及 Cauchy。与 $E$ 上的代价相加得 (2)。

## 先验之间的线段

设 $\pi_t=(1-t)\pi+t\pi'$，$0<t<1$。得分 $s_t=d(\pi'-\pi)/d\pi_t$ 在每个内点有界且均值为零。它给定 $A$ 的条件均值就是 $d(\pi' K-\pi K)/d(\pi_t K)$，$U$ 同理。直接积分有
$$
               \int_0^1(1-t)\,\pi_t s_t^2\,dt=D(\pi'\Vert\pi).
$$
确实，取 $\pi+\pi'$ 作参考，两端密度记为 $a,b$，逐点积分得到 $b\log(b/a)-b+a$。$a=0<b$ 时积分发散，也合乎定义。对两个输出用相同恒等式，故 (2) 推出 (3)，无需给输出密度先加正则项。

## 截裁坐标

若起初只有 $|g|\le B$ 及某个 $p>2$ 的 $\|b\|_p\le C_p u$，保留 $|b|\le 1/(4B)$ 的部分，余下归入 $r_z$，将 $\epsilon$ 增加至多 $C_{p,B}u^p$ 即得 (1)。有全部固定高矩时，可以选取任意预定的 $p$。
