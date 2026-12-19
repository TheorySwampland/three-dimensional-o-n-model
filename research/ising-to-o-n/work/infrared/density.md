# 同一温度下密度为一的荷二下界

采用[全尺度荷二下界](harmonic.md)的三维自由 XY、$g_s(r)$ 与 $k_s(r)$。若 $\beta_\chi<\beta_m$，则对 $(\beta_\chi,\beta_m)$ 中几乎每个 $s$，存在自然密度一的正整数集 $I_s$，使 $i\in I_s$、$r=2^i$ 时

$$
 \boxed{\quad
 \frac{\sqrt{r k_s(r)}}{g_s(r)}
   \ge c\,\frac{r^{3/2}g_s(r)}
        {(1+\log^+(r^{3/2}g_s(r)))\,(\log i)^5}.
 \quad}                                                                    \tag{1}
$$

可在同一个集合上再要求

$$
 \frac{r k_s(r)}{g_s(r)^2}\ge c\frac{i}{(\log i)^{12}} .                    \tag{2}
$$

将常数和有限多个起始指标纳入集合的选取即可。特别地，若在候选开温区中正测度的温度上，有一组上密度正的二进指标满足

$$
 k_s(2^i)\le C_s\,2^{-i} i^{1-\epsilon_s}g_s(2^i)^2
 \quad\text{且}\quad \epsilon_s>0 ,
$$

就会矛盾。没有假定倍增、指数存在或不同温度的二点有统一比例。

## 选择温度增量

定义

$$
 b_i(s)=\log\big(2^{3i/2}g_s(2^i)\big),\qquad a_i(s)=1+\max(0,b_i(s)).
$$

因为 $g$ 随逆温度不减，$a_i$ 单调不减，且在 $s>0$ 上 $1\le a_i\le1+C i$。对 $i\ge3$ 置

$$
 \delta_i(s)=\frac1{a_i(s)(\log i)^3}.
$$

在任一固定紧子区间 $J$ 内，充分大的 $i$ 保证 $s-\delta_i(s)>\beta_\chi$。称一个温度在指标 $i$ 上有大跳，若

$$
 a_i(s)-a_i(s-\delta_i(s))>2.
$$

对 $a_i(s)\in[n,n+1)$，这个事件要求 $a_i$ 在 $[s-1/(n(\log i)^3),s]$ 中越过水平 $n-1$。若水平恰与一段常数值重合，取达到或超过它的第一点即可。因而相应 $s$ 的测度至多为 $1/(n(\log i)^3)$，对 $1\le n\le1+C i$ 求和至多 $C/(\log i)^2$。不要求单调函数连续。

在 $2^j\le i<2^{j+1}$ 上平均大跳的指标函数，所得量在 $J$ 上的积分至多 $C j^{-2}$。故几乎处处这些平均值趋零。对每个这样的 $s$，大跳指标的自然密度是零。紧子区间作可数穷竭即可。

## 空间尺度的异常变化

固定其余任一 $s$。由[净流倒数和](inverse.md)有

$$
 \sum_{i\ge1}e^{-2b_i(s)}<\infty .
$$

因此 $b_i(s)\ge\frac12\log i$ 的指标集密度一。事实上反事件的指标倒数可和，故其自然密度为零。又因为 $g_s$ 不增，$b_{i+1}-b_i\le(3/2)\log 2$。$b_i$ 有下界，故 $1\le i\le N$ 的相邻下降量正部之和为 $O_s(N)$，相距七步的下降量也如此。特别地，除去一个密度零的集合，

$$
 b_i(s)-b_{i+7}(s)\le \log\log i .
$$

与上一段的结论同时应用在 $i+7$，在余下密度一的指标上，令 $t=s-\delta_{i+7}(s)$，便有

$$
 b_{i+7}(t)\ge b_i(s)-\log\log i-2,\qquad
 s-t\ge\frac{c}{a_i(s)(\log i)^3}.
$$

第一式用了 $b_{i+7}(s)\to\infty$ 以去掉正部，第二式用了七步增长量的一致上界。

## 合并

[两温度下界 (1)](harmonic.md#结果)取输入半径 $2^{i+7}$、输出半径 $2^i$，给

$$
 2^{2i}\sqrt{k_s(2^i)}
 \ge c(s-t)\exp(2 b_{i+7}(t))
 \ge c\frac{\exp(2 b_i(s))}{a_i(s)(\log i)^5}.
$$

除以 $\exp b_i(s)$ 得 (1)。函数 $e^x/(1+x)$ 在正半轴上不减，再用 $b_i(s)\ge\frac12\log i$ 并平方，得 (2)。

## 不用倍增的幂次推论

若在 $[\beta,\gamma]\subseteq[\beta_\chi,\beta_m]$ 上对全部整数 $r\ge r_0$ 一致有
$k_s(r)\le C r^{-2\delta}g_s(r)^2$，$\delta>0$，则对所有 $s\in[\beta,\gamma)$，

$$
 g_s(r)\le \frac{C'}{\gamma-s}r^{-1-\delta}\qquad(r\ge1).                 \tag{3}
$$

确实，令 $f_j(s)=2^{j(1+\delta)}g_s(2^j)$，两温度估计给
$f_j(t)\ge c(t-s) f_{j+7}(s)^2$ 对 $s<t\le\gamma$ 及 $j\ge j_0=\lceil\log_2 r_0\rceil$ 成立，必要时将 $r_0$ 增至一。若某 $f_n(s)>4/(c(\gamma-s))$，每步将当前逆温度增加 $2/(c f_n(s))$ 并将 $n$ 换成 $n-7$，以新数值重复，直到指标在 $[j_0,j_0+6]$。每步数值至少加倍，故总温度改动小于 $\gamma-s$。最后的数值至多为 $2^{(j_0+6)(1+\delta)}$，因此开头的 $f_n(s)$ 也有这个上界。结合原阈值并由单调性补全其它半径即得 (3)。这一步本身不需要 [跨尺度权](chain.md) 中举例使用的倍增性，但后者给出的结论是在二进尺度上可和。
