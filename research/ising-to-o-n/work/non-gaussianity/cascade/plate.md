# 只用一份确定薄层场控制所有稀疏累加

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，$N=3,4$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态 $\mu$。固定两个块，维数分别为 $d,e\le2$，写 $q_i=|P_A s_i|^2-d/N$。沿用[开关试验](switch.md#两个相反方向的开关)的非负磁窗、测量盒 $I$、四阶亏损 $D$、二进半径 $R$ 及
$$
          n=R^3,\quad b=b_R,\quad m_R=n b,\quad Y=n b^2.
$$
可使用光滑磁窗或实心盒，磁窗同 $I$ 有固定比例的第一坐标空带。以下不假设 W。

## 结论

固定 $A>0$ 和 $0<\epsilon<1/4$。取充分小的固定 $\eta>0$，要求在所取半径有
$$
                 b_r\lesssim (R/r)^{1+\eta} b
                                  \qquad(1\le r\le R).
$$
令 $\chi=\epsilon/20$。对二进分数 $1/R\le v\le1$，按第一坐标每 $vR$ 张平面一段将 $I$ 划成厚度 $vR$ 的薄层，沿用[逐面分段](finite.md#速率和矩条件)的对齐方式，边缘可截短。记该划分为 $\mathcal D_v$。对每层 $B$ 令
$$
       H_B=\sum_{i\in B}q_i,\qquad
       \langle U\rangle_{t,B}
               =\frac{\mu(U e^{t H_B})}{\mu(e^{t H_B})},\qquad
       \lambda_v=v^{-1-\chi},\qquad h_v=\lambda_v/m_R .
$$
这是原图上的有限区域扰动，不含磁窗、开关或任何随机报告。写
$$
     r_v=\frac1n\sum_{B\in\mathcal D_v}
                  \big(\langle H_B\rangle_{h_v,B}
                                   -\langle H_B\rangle_{-h_v,B}\big).
$$

如果 $D\to0$，必有
$$
     \boxed{\qquad
        \max_{\substack{1/R\le v\le1\\ \lambda_v\ge D^{-A}}}
                      \frac{r_v}{b\lambda_v^{1-\epsilon}}
                         \longrightarrow\infty .
           \qquad}                                                  \tag{1}
$$
空集的最大值取零。这是对每一对固定 $A,\epsilon$ 的陈述，允许需要的纪录指数随它们趋近一。特别可取一层、一个符号使该层在有限场下的每点平均响应至少为 $c b\lambda_v^{1-\epsilon}$。在该层用两倍场，由凸性也得到对数配分的下界。

因为[齐次场](field.md#齐次响应)的 $\mathcal M(h)$ 给 $r_v\le C\mathcal M(h_v)$，(1) 同样要求在这些层中
$$
             \max_v\frac{\mathcal M(\lambda_v/m_R)}
                        {b\lambda_v^{1-\epsilon}}\to\infty .
$$
[牛顿极限下的压强](../frequency/pressure.md)对每个固定正强度已经给出发散。此处要求强度大于 $D$ 倒数的任意指定固定幂，并须超过该强度的一个近一次幂。下面并未得到这种强度下的相反上界。

## 较大厚度的费用

用[有限套试验](finite.md#速率和矩条件)的速率 $\lambda_k(s)=(\tau/Y)\omega_k(s)$，与上文不含时间参数的场强倍数 $\lambda_v$ 区分。允许在 $d_k^{-8}$ 以下继续减速，只要保留该页 (1) 的分位条件。取 $\tau=\sqrt D$。若需要，也可以先把 $D$ 换成趋零的严格上界。有限支撑的非零正磁窗实际有 $D>0$，由有界性及单窗实根式可知。

取 $A_1=A+1$。在 $v>D^{A_1}$ 的各档中，两个开关所需的三阶累积量平方积分总计为 $o(Y)$。具体地，[开关的近项 (4)](switch.md#深点换成一个开关)的证明可将切向范围直接取整面，得单档上界
$$
              C_\eta \tau Y v^{-40\eta}.                            \tag{2}
$$
核对无切向限制的情形，在该证明第 3 步取 $z=1$，必要时放大一个固定倍数。浅点对的总个数为 $O(n^2v)$，初值协方差和仍为 $O(nY v^{1-2\eta})$，累加区域使用[整层的矩](scatter.md#一段内的目标)，其余第 1、2 步都没有用到 $z$ 的正幂。绝对和是 $O_\eta(n^2 b^2 v^{1-23\eta})$，按截断乘回 $C(\tau b/Y)b v^{-1-4\eta}$ 即有 (2)。若 $\eta<1/(100 A_1)$，求和后除以 $Y$ 得 $O_\eta(D^{1/2-40\eta A_1})=o(1)$。

因此[正权表的充分条件 (1)](row.md#只按振幅协方差选取正权)只要在
$$
                         1/R\le v\le D^{A_1}                        \tag{3}
$$
成立即可。确实[必须保留的费用](finite.md#缩到这张表仍需支付的费用)删除其它档至多损失上述 $o(Y)$，随后各档分别使用稀疏累加上界。下文只需对 (3) 设计附加的减速。

## 在开关实验中同时计算零场后验

反设 (1) 不成立，取子列使所有 (3) 中的 $r_v\lesssim b\lambda_v^{1-\epsilon}$。因 $(1+\chi)(1-\epsilon)<1-10\chi$，有
$$
                         r_v\lesssim b v^{-1+10\chi}.               \tag{4}
$$
照[两份倾斜的后验均值](envelope.md#两份倾斜的后验均值)，在每份报告历史上同时计算零场 $\mu$ 的后验 $\pi_s$。另将它乘 $e^{\pm h_v H_B}$ 并归一化，得到 $\pi_s^{\pm,B}$。对 $k\in B$ 记
$$
          D_{vk}(s)=\pi_s^{+,B} q_k-\pi_s^{-,B}q_k\ge0 .
$$
在零场下运行同一套规则，每个 $D_{vk}$ 都是非负超鞅。确实在乘上任意逐点正权以后振幅格条件仍成立，所用的两套倾斜在每个坐标上的均值都夹住 $\pi_s q_i$，因此两份均值的漂移分别非正、非负。特别
$$
      \sum_{k\in I}\mathbb E_\mu D_{vk}(s_k)\le n r_v
$$
对各自任取的确定报告时刻 $s_k$ 成立。

取 $d_*=5\chi$，以[开关的分母 (2)](switch.md#一份时钟) $d_k$ 为基础，令
$$
     \omega_k(s)=\left(d_k(s)+
             \sum_{v\ {\rm 满足}\ (3)}
                      \frac{D_{vk}(s)}{b v^{-1+d_*}}\right)^{-8}.     \tag{5}
$$
$d_k$ 始终由开关先验 $\nu$ 及其后验计算。固定格距时只有有限个信号，全部附加量是报告值与累计精度的光滑函数，分母有正下界，故这仍是可实现的规则。由 (4) 和各点的启用时长为一，附加和在 $\mu$ 的实验下的时空平均一次矩至多 $C\sum_v v^{5\chi}$。改回 $\nu$ 时，原自旋边缘密度 $L=(1+A_{\rm mag})(1+B_{\rm mag})/Z$ 的二阶范数有界，给定自旋的报告律相同。故附加和在 $\nu$ 下满足所需分位条件，原 $d_k$ 的一次均值仍有界。无须对 $\nu$ 的附加和取负阶速度的矩。

## 只需用同一个薄层场夹住所有稀疏权

取 $\delta=\chi$，在 (3) 中的任意一层 $B$ 上允许 $0\le a_k\le1$ 为任意可预测权，满足逐路径
$$
                  \int_B\sum_k a_k\omega_k^{-1/8}\,ds
                                      \le n v^{2-\delta}.
$$
其中积分在本段启用的全部点和时刻进行。可以只在其任一确定子段累加。置
$$
       M=n b v^{1-\eta},\qquad
       W_s=\int^s_B\sum_k a_k q_k\,dt,\qquad
       V_s=M^{-1}\int_B^s\sum_k a_k(q_k-\pi_t q_k)\,dt .
$$
令 $\alpha=v^{-\chi}$。在历史固定后，将 $\pi_s$ 乘 $e^{\pm\alpha W_s/M}$。因 $W_s$ 的各系数都在零与一之间，$\alpha/M\le h_v$，新后验每个坐标的均值都夹在 $\pi_s^{-,B}$ 与 $\pi_s^{+,B}$ 所给的两数之间。这里只使用乘积倾斜下的格条件，不用对权函数的单调性作假设。故两方向位移 $\Delta_k^\pm$ 都满足
$$
                    \omega_k^{1/8}|\Delta_k^\pm|
                                    \le b v^{-1+d_*}.
$$
这正是[稀疏累加加场 (2)](shadow.md#用两份额外后验估计指数矩)所需的**原参数**估计。对零场实验中的 $V_s$ 使用该页 (3)，其指数上界为 $C\alpha v^{d_*-\delta+\eta}\le C$。得到每个固定 $p$ 都有
$$
                       \|V_s\|_{2p,\mu}\lesssim_p v^\chi .
$$
按上述 $L$ 换回开关实验，仍有 $\|V_s\|_{p,\nu}\lesssim_p v^\chi$。在子段末将 $W_s$ 减去开关后验均值，正好消去 $V_s$ 定义中只依赖报告的项，所得量的 $p$ 阶范数至多 $C_p M v^\chi$。

取固定 $p>2/\chi$、$\xi=1/10$，再将 $\eta$ 选到满足[单行条件](row.md#只按振幅协方差选取正权)及前面的全部小量条件。每个代表的正权 $a_k=\omega_k^{7/8} L_{ck}$ 都有上述预算，因为 $\omega_k^{7/8}\omega_k^{-1/8}=\omega_k^{3/4}$。故在每个所需的确定子段，段末中心化的 $p$ 次矩除以 $M^p$ 至多 $C_p v^{p\chi}\lesssim v^{1+\xi}$。该页的子段版本与 (2) 排除 $D/\tau,\tau\to0$，矛盾。这就证明了 (1)。
