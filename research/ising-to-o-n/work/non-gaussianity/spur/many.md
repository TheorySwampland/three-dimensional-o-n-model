# 一整族横向探针只支付一次换场

**研究推导，待复核。** 沿用[换场比较 (1)](change.md)，$\epsilon=\sqrt d+\mathbb E_0(V_{q_*}-1)_+$，$\beta=\epsilon\log(e+1/\epsilon)$，初始 $V_{q_0}=1$。任意整数 $N\ge2$，对 $m$ 对预先给定的实窗
$|g_j|,|h_j|\le f$，令
$$
   \mathcal E(a)=\left\{
     \max_{1\le j\le m}\sup_\tau
       |V_{q_\tau}(g_j,h_j)-V_{q_0}(g_j,h_j)|>a
                  \right\}.
$$
当 $N\le4$ 时取全部前缀；当 $N\ge5$ 时只取末态。对 $0<a\le1$ 和 $s=t^2/2\ge 1$，
$$
 \boxed{\qquad
      \mathbb P_0(\mathcal E(a))
         \le C m e^{-c s a^2} + C\beta s/a^2 .
 \qquad}                                                            \tag{1}
$$
常数绝对。故只要 $\beta\log(2m)=o(a^4)$，上式就趋零，允许看过链后才在给定表内选测试。固定 $a$ 时可取 $\log(2m)=o(1/\beta)$。场强可按比较中的误差和探针数目决定。

## 在一次筛选中换回

用 $R_s=d\mathbb P_t/d\mathbb P_0$。按[末态压力下界](change.md#只用末态的证明)，
$$
          -\log R_s\le s(1-V_{q_*})+\tfrac12 s^2 d_{q_*}.
$$
任取固定小常数 $\eta>0$，定义好事件为
$$
   V_{q_*}\ge1-\eta a^2,\quad
   \sup_\tau V_{q_\tau}\le2,\qquad
   d+\sup_\tau d_{q_\tau}\le \eta a^2/s .
$$
这里 $\tau$ 遍历与题式相同的一组时刻。其补事件按无场律有概率至多 $C_\eta\beta s/a^2$，由[末态控制全部前缀](lock.md#条件期望)或只用[末态矩估计](change.md#只用末态的证明)。若初始 $d>\eta a^2/(2s)$，直接放大常数。好事件上两处从带场的 $C$ 换回无场的 $V$，由[单窗控制 (1)](field.md)各付至多 $a/4$，只需 $\eta$ 充分小。

好事件上的密度下界是 $e^{-3\eta s a^2/2}$。因此对整个事件一次换场，再在带场桥上用[纵场浓度 (1)](../amplitude/transverse.md#窗桥和场)作并集界，得到
$$
   \mathbb P_0(\mathcal E(a))\le
      C_\eta\beta s/a^2+C m\, e^{(3\eta/2-c_0)s a^2}
$$
其中 $c_0$ 与 $\eta$ 无关。先取 $\eta<c_0/3$ 即得 (1)。这里利用了坏事件自身的指数代价，若直接用两个整桥律的总变差，则会出现 $\beta s^2$。最后在 $\beta\log(2m)=o(a^4)$ 下取 $s a^2$ 远大于 $\log(2m)$ 且远小于 $a^4/\beta$ 即可。

例如对 $k$ 份非负分拆 $f=\sum_{i\le k} f_i$，可取所有系数分别为 $\pm1$ 的分拆线性组合，$m=4^k$。它们同时给出所有系数绝对值至多一的组合的双线性型比较，由逐个线性变量取端点即知。这一结论不控制矩阵各项绝对值的总和。
