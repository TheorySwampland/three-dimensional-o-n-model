# 每一份可单独读取整根格柱

**研究推导，待复核。** 取[固定直径读数](localword.md#结论)及[斜面](oblique.md#结论)的三维最近邻零场球面原态，任意固定有限 $N\ge3$，偶周期磁化率端点 $\beta_*$。一根格柱指 $u+\mathbb Z e_3$，$u=(u_1,u_2,0)$。以下允许给定每根柱上整列自旋的一份任意二阶函数，再对不同柱的函数求和。**只取闭线性张成**，不取不同柱所生成的整个可测域。

## 结论

给定 $a\ge1$，$q,L,B_d$ 取[固定格差](../cascade/difference.md#检验)的定义。若 $\mathcal U_d$ 为 $|u|_\infty\ge d$ 的柱读数的闭线性张成，则
$$
        \boxed{\qquad
        \|\operatorname{proj}_{\mathcal U_d}(L^a q)_0\|_2
                              \le C_a d^{-2a} B_d .
                   \qquad}                                         \tag{1}
$$
$L$ 仍是三维格点 Laplace 的负值。对 $|s|\le1/16,\ b_0\in[0,1)$ 的[斜面 $\Sigma$](oblique.md#结论)，若 $f$ 在所含格柱的读数闭线性张成中，$v=e_1,e_1-e_2,e_1+e_3$ 任取，则
$$
   \boxed{\quad
       \rho_f\{|1+e^{\mathrm i n v\cdot\xi}|<\delta\}
          \le C(\delta+1/n)\|f\|_2^2,
             \qquad n\ge2,\quad0<\delta<1/4 .
                        \quad}                                      \tag{2}
$$
特别有不依赖斜率的反号间隙。对一份固定 $\Sigma$，若整层上有一列近乎反号的单位读数，那么它们向这些单柱函数之和的投影趋零。

## 两个方向都没有短程修正

只须考虑有限和，每根柱只用有限位置，最后取二阶闭包。采用[矩阵谱记号](frequency.md#结论)，将各柱函数分别平移至原点柱，减去均值并取有限维复线性张成。可在表中加入 $q_0$。写 $\xi=(\xi_1,\xi_2,\xi_3)$、$r=|\xi|_\infty$，$W(\xi)[F]$ 为其中任一方向的平移谱密度。

柱读数在第一轴及第二轴都是支在零面上的反射偶读数。故在任选其一为时间 $t$、其余频率为 $p$ 时，直接有
$$
      W(t,p)[F]=\int P_\lambda(t)\,\nu_{F,p}(d\lambda),
         \qquad P_\lambda(t)=
             \frac{1-\lambda^2}{1-2\lambda\cos t+\lambda^2}.
$$
事实上[长距离谱公式 (4)](frequency.md#奇偶两份长距离谱)从零步起成立，时间积分给横动量边缘密度，按此分解联合谱即可。$\lambda=1$ 由混合性排除，$\lambda=0$ 时取 $P_0=1$。由[谱锥](../../ward/flux/cone.md#联合谱的下界)，$1-\lambda\gtrsim |p|_\infty$。因此
$$
 \begin{aligned}
       |\partial_j^k W(\xi)[F]|&\le C_k r^{-k} W(\xi)[F],
                                                  &&j=1,2,\\
       W(\eta)[F]&\le C\max(1,r^2/|\eta|_\infty^2)\,W(\xi)[F],
                                                  &&\eta_3=\xi_3 .
 \end{aligned}                                                       \tag{3}
$$
第一式逐核微分。第二式和[不同频率比较 (2)](localword.md#不同频率上的矩阵谱比较)一样，先把绝对值增大的坐标移完，再移动减小的坐标。两式都先对几乎所有横频率用，在非零频率上按谱密度的光滑性取连续延拓。特别令 $J(\xi_3)=W(\pi,\pi,\xi_3)$，由两次单调性和 (3)，
$$
                    J(\xi_3)\preceq W(\xi)\preceq C r^{-2}J(\xi_3).
                                                                    \tag{4}
$$
所有常数与每个函数沿第三轴的支撑直径无关。

## 对两维频率作截断

沿用[小盒内的逼近](localword.md#一份支在小盒内的逼近)，只在第一、二坐标卷积。$H_F(\xi)=\Lambda(\xi)^a W_{q_0,F}(\xi)$，其中 $\Lambda$ 仍含三个坐标，$\mathscr J_d$ 只剩两个卷积因子。用 (3) 取代该页的矩阵比较，$k=2a+4$，有
$$
     |(I-\mathscr J_d)H_F(\xi)|
        \le C_a d^{-2a}(1+dr)^{-4}
                            \sqrt{W(\xi)[q_0] W(\xi)[F]} .           \tag{5}
$$
确实沿所动两轴的相对微分可直接极化，$W(\xi)$ 的零空间用极限处理。小位移的 Taylor 余项仍付 $r^{2a-k}$，包括 $|\xi_3|=r$ 时。大位移只须 $u^{2a}\max(1,r^2/u^2)\le(r+u)^{2a}$，其中 $u$ 是移动后的三维频率模。

给 $f=\sum_{|i|_\infty\ge d}\tau_i F_i$，每个 $i_3=0$。在 (5) 先按固定方向卷积，之后代 $F=\sum e^{\mathrm i i\cdot\xi} F_i$。所截断部分积分为零，因为每项的前两个坐标中有一个绝对值至少为 $d$。按[高阶预测 (5)](localword.md#代回原态)的 Cauchy 和 Fejér 核求和即得 (1)。这里不需要以各 $F_i$ 方差之和上控谱误差。

## 反号频带

给斜面上的 $f=\sum_{i}\tau_i F_i$，各 $i_3=0$。写 $a(\xi)=\sum_i e^{\mathrm i i\cdot\xi}F_i$，则 $w(\xi)=W(\xi)[a(\xi)]$ 是其谱密度。由 (4)，
$$
          M:=\int\sum_i J(\xi_3)[F_i]\,d\xi_3\le\|f\|_2^2 .
$$
这是在前两频率积分时用 Parseval。令 $d_*=(1,-s,0)$，再固定 $\xi_1,\xi_3$，只对 $\xi_2$ 作同样计算。由于各 $i_2$ 不同，$|d_*\cdot i|\le1$，故
$$
   \int J(\xi_3)[a(\xi+h d_*)-a(\xi)]\,d\xi_2
                                   \le h^2\sum_i J(\xi_3)[F_i].
$$
在 (2) 左侧的频带上 $r\ge1/n$。对 $0\le h\le1/(4n)$，由 (3)、(4) 得
$$
       w(\xi+h d_*)\ge c w(\xi)
           - C r^{-2} J(\xi_3)[a(\xi+h d_*)-a(\xi)].
$$
最后一项沿频带的积分至多 $C n h^2 M$，用 $r^{-1}\le(|\xi_1|\vee n^{-1})^{-1}$ 即可。对 $h$ 平均，如[移动量平均](oblique.md#对移动量平均)得 (2)。恢复均值、取闭包及推导近乎反号的正交性，同该页末节。
