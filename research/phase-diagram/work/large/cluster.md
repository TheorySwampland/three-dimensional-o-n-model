# 宽插入窗中的活动窗

研究推导，待复核。采用[小插入窗](disperse.md)的记号，改取 $1\le d\le s\le N$，仍要求 $d\le N^{7/10}$。$o,q$ 宽 $s$，$i,j$ 宽 $d$，$p$ 的宽度在 $d$ 与 $s$ 之间。用光滑平均，可以将 $p$ 细分至宽 $d$。则
$$
       \boxed{\qquad
         |\mathcal E_{A+Q}(i,j)|\lesssim_\circ
                              \frac1{s d^{1+1/400}}.
       \qquad}                                                     \tag{1}
$$
若 $d\ge s^{99/100}$，[通用扣除截距 (1)](gain.md#结论)已给出 (1)，因为 $\Phi(A+Q)=1/\sqrt{sd}$。以下假设 $d\le s^{99/100}$。先列出[窄内窗](tight.md)中需要的改进。

## 两边星与响应

置 $l=s^{1/2}d^{-1/20}$，$\phi=1/\sqrt{sd}$。用 $z,z_j$ 表示 $p,j$ 窗中心。有
$$
 \begin{aligned}
   |H_{A+Q}(x)|&\lesssim_\circ \phi/l^2+1/(s(d+|x-z|)^2),\\
   |F_{A+Q}(x,y)|&\lesssim_\circ d^{-9/20}/s ,\\
   |H_{A+V}(x)|&\lesssim_\circ d^{-1/2}s^{-4/5}
                 +s^{-1}(\langle x-i\rangle^{-1}
                                    +\langle x-z_j\rangle^{-1}).
 \end{aligned}                                                       \tag{2}
$$
第三行先固定 $i$，第二行在 $p$ 固定时也有 $O_\circ(1/s)$。整个证明可取 $W=C s$。由[近区估计 (3)](reach.md#可调用的估计)，$o$ 平均后 $|H_A|\lesssim_\circ s^{-2}, |F_A|\lesssim_\circ1/s$。

验证第一行。对角测试半径 $l$，分部为 $O_*(\phi/l^2)$。换核用[换核 (2)](reach.md#近区)及粗界，$N^{-1}$ 两项按[活动星](induct.md#在新尺度上继续使用偏移星)和双活动平均，至多 $O_\circ(\phi/N)$。$o,q$ 接触至多 $O_*(l\phi s^{-5/2})$，$p$ 接触留 $O_\circ(1/s)$ 乘行和给出所列峰。$H_A F_Q,H_Q F_A$ 代价分别是
$$
       O_\circ\left(\frac{l\phi}{s^2}\right),\qquad
       O_\circ\left(\frac1s
             \left[\frac1{sd}+\frac{l}{ds^2}+\frac{l\phi}N\right]\right),
$$
这里用[加强的单边定位](star.md#加强单边的余项)。都在第一行内。

第二行以同一 $l$ 作六维反演。平滑余项及 $N^{-1}$ 项分别为 $O_*(\phi/l),O_*(l\phi/N)$，后者仍用两活动平均及活动星。$H_{A+Q}(x)g(x-y)$ 的常数部分乘 $O(l)$，峰部分乘核后至多 $O_*(1/(sd))$，因为尺度 $u$ 的层质量 $O(u^2)$ 而两个因子的平均界为 $O(1/(s(d+u)^2)),O(1/u)$，先平均 $y$。$p$ 接触时由 $p$ 的宽窗知每层代价至多 $C u^2\min(u^{-3},d^{-3})/s$，总计 $O_\circ(1/(sd))$。$o,q$ 接触上界改成 $O_*(l^2\phi s^{-5/2})$。最后两个乘积的费用为
$$
       O_\circ(l^2\phi/s^2),\qquad
       O_\circ\left(\frac1s
           \left[\frac1s+\frac{l^2}{ds^2}+\frac{l^2\phi}N\right]\right).
$$
故总量在 $O_\circ(\phi/l)$ 内。$p$ 固定时把所用 $d$ 取一。

第三行按[窄内窗 (3)](tight.md#再接一条边时保留峰)改半径为 $k=s^{2/5}$。分部、换核、$N^{-1}$ 两项分别用 $d^{-1/2}$ 乘 $k^{-2},N^{-1}+kN^{-3/2},N^{-1}$。$o$ 接触及 $H_A F_V$ 用 $O_\circ(k d^{-1/2}/s^2)$。$V$ 接触留 $O_\circ(1/s)$ 乘峰。$H_V F_A$ 按 $H_V$ 两峰与行和卷积，再取 $j$ 平均，得到两项一次倒数及 $O_\circ(k/(sN))$。这些均在 (2) 内。

## 最后的对角测试

用中心 $i$、半径 $h=s^{13/50}$，此处固定 $i$，$W=C s,\ \Phi(A+Q+V)=1/(d\sqrt s)$。下列费用都乘了 $sd$。

* 分部给 $O_*(\sqrt s/h^2)$，换核及 $N^{-1}$ 项直接给 $O_*(h\sqrt s/N)$，$o,q$ 接触给 $O_*(h/s^2)$。
* $H_A F_{Q+V},H_{Q+V}F_A$ 共为 $O_\circ(h/\sqrt s)$。$H_Q F_{A+V},H_{A+Q}F_V$ 用 (2) 第一行及单边定位，$j$ 给 $d^{-1/2}$，合计至多
  $$
       O_\circ\left(\frac1{\sqrt d}
                     +\frac h{\sqrt s}+\frac{h d^{1/10}}{\sqrt s}\right).
  $$
* $H_V F_{A+Q}$ 用 $H_V$ 的两峰卷积，共为 $O_\circ(d^{-9/20}(1+h\sqrt d/N))$。这里 $j$ 窗产生的 $(d+|x-z_j|)^{-2}$ 在行和上只付 $O(1/d)$。$H_{A+V} F_Q$ 用 (2) 第三行和 $F_Q$ 的 $\phi$ 粗界，给 $O_\circ(h s^{-3/10}+\sqrt{d/s})$。

* $p,j$ 接触行先固定接触标签，主项至多为 $O_\circ(1/s)$ 乘行和，依据 (2) 第二行。在 $p$ 接触的 $F_{A+V}(q,y)$ 中交换点积，取固定 $y$ 和宽 $q$ 作新的 $Q$ 即可。各行平均后乘 $sd$ 至多 $O_\circ(1/d)$。这些接触及 $i$ 接触的 $N^{-1}$ 项仅需保留未接触的近端宽窗，合计 $O_\circ(s^{-1/2})$ 以内。
* $i$ 接触时，$g(i-j)F_{A+Q}(i,y)$ 给 $O_\circ(d^{-9/20})$，两条边分开的乘积给 $O_\circ(\sqrt{d/s})$。$F_{A+Q}(j,i+w)$ 的平移移给 $i$ 的权，代价 $O_\circ(1/d)$。留下的行和与截距之差用两活动平均给 $O_*(\sqrt{s/d}(h^{-2}+N^{-1}))$。

上面各项均为 $O_\circ(d^{-1/400})$，特别 $\sqrt{d/s}\le d^{-1/198}$。除回 $sd$ 即证 (1)。
