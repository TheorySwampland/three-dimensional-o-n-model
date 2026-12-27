# 在报告开始前确定全部的无序对密度

**研究推导，待复核。** 在[逐面和报告](twinscan.md)中，用两份独立原图的真实无序振幅对，先定义每一段末端的非负读数。下面证明[一档非负系数](stripband.md)及[分离格柱](stripcross.md)的结论仍可用。不同段的无序对均从同一份原始双样本取，报告不改变给定无序对后的标号顺序律。

## 一个固定的段

取 $0<\eta\le1/100,\ \rho=1+\eta,\ \beta=1-2\eta,\ \gamma=1-3\eta,\ \delta=\eta$，取[所需的列平方和 (7)](twinscan.md#所需的列平方和)中 $B_t\ge\tau^{-1/4} t^\eta$ 的档。时间按长 $l/2$ 的对齐块分段，$l=1$ 用单位段。仍用 $n_t=nt,\ Y_t=Yt^\beta$ 及[终点矩](stripprice.md#终点矩)的 $\mathcal E_t$，这里的信号是两个输入的和 $U$。

每段 $B=[a,d]$，按[逐列实验](stripprice.md#设置与判据)取行 $P,i$。用 $\mathcal U_B$ 表截至第 $d$ 面的所有已启用位置的无序对 $\{q_j,q'_j\}$。定义
$$
              z_{P i}=\frac1b\mathbb E[P^- V_i\mid\mathcal U_B].
$$
右边只在先验取条件期望。因报告只读 $U$，在给定记录后重取该条件期望不改变它。由[无序对的排序](../discovery/plane.md#一枚新点的预测)，
$$
   z_{P i}\ge0,\quad \widehat z_{P i}(d)=a_i^P(d)/b,\quad
   \mathcal E_t z\lesssim1,\quad
              \|z_{P i}\|_p\lesssim_p t^{-\rho}.
                                                                    \tag{1}
$$
末式只需将两份真实自旋过去都给出，用一侧原图预测及 $P$ 的矩。$l=1$ 时可直接用 $b R^\rho\gtrsim1$。各个标号仍允许沿[消矩平均](stripband.md#平均未来位置)扩大到深度在 $[l/4,3l]$ 的恒定倍数的行，且只取 $i\in I$。由[截停界 (6)](twinscan.md#所需的列平方和)，$\mathcal E_t |\widehat z(d)|^2\le C$。

在第 $k$ 面按 $v_{P i,j}=\mathbf1_{\{i\in E_l(k)\}} K^P_{ij}/T_{jl}$ 取列，零分母取零。置
$$
       W_{P i}(s)=\int_a^s\sum_{j\in J_r}v_{P i,j}(r) U_j\,dr,
               \qquad w_{P i}=
                 \frac{W_{P i}(d)-\widehat W_{P i}(d)}{\sqrt{Y_t}} .
$$
有
$$
        \boxed{\quad |B_t-t^{\beta/2}\mathcal E_t(zw)|
                    \lesssim \tau^{3/4} t^{(\delta+\beta+\gamma)/2} .
              \quad}                                                \tag{2}
$$

## 向量和及漂移

在[向量值凸比较 (1)](stripvector.md#一份向量值的凸比较)中，将输入换成 $(q,-q')$。两份列系数是 $v_j/\sqrt2,-v_j/\sqrt2$。逐块在后验用正关联，整层包络矩再按原图两个独立样本的薄层和支付。由此[时段中心化 (3)](stripvector.md#一段上的读数)仍成立。对每份已选定的左半段用[和报告时钟](twinscan.md#不同时刻的一份交叉费用)，再作同页的兄弟段求和，可得
$$
    \mathcal E_t w^2\le C,\qquad
    \sum_{B,P,i}\mathbb E\int_B\sum_j\lambda_j
           |\operatorname{Cov}_s(W_{P i}(s),U_j)|^2 ds
                     \le C\tau t^\gamma n Y_t .
$$
第一项对任意块末选取的列范数一致有界的系数也成立，不需要可预测性。

对 $\operatorname{Cov}_s(P^-V_i,W_{P i}(s))$ 用创新乘积公式，取均值。新系数给 $\sum_j v_{P i,j} K_{ij}^P$，漂移为
$$
             -\sum_j \lambda_j K_{ij}^P
                          \operatorname{Cov}_s(W_{P i}(s),U_j).
$$
在这一步可以把漂移中 $K$ 的平方费用按[逐面和报告 (1)](twinscan.md#先验和速率)截到 $C\sqrt{\tau}Y t^\delta$，但须注意 $W_{P i}$ 在第一次给行加系数后可能保留到行退出当前距离档。此处所有仍保留的行都未到达自己的终点。$l\ge2$ 时当前距离介于 $l/2$ 和 $3l$，故同时用相邻的有界多个距离档即可。$l=1$ 时在单位段上直接用原档。按 Cauchy 合计，除以 $\sqrt n\,Y$ 得 (2) 的误差。初值为零，终点 $W$ 只读和与报告，故可在乘积中直接将 $P^-V_i$ 换成 $b z_{P i}$。这给出了 (2) 的主项。

## 搬到同一段的两个实际位置

由 (1)、(2)，和[删减读数](striprare.md#截掉小系数和大行)相同，$t\lesssim_\eta\tau^{1/(12\eta)}$，且 $\mathcal E_t z^2\lesssim_\eta t^{-1-2\eta}$。同[幅度选择 (2)](stripband.md#结论)，可取
$$
      1/2-3\eta\le a_*\le1+\eta,\qquad
           t^{-a_*}\le\sqrt{n_t}x_{P i,j}\le t^{-a_*-\eta}
                \quad(x_{P i,j}>0)
$$
的非负矩阵，列平方和有界，行支撑数至多 $n_t t^{2a_*-20\eta}$，使
$$
     \left|\mathcal E_t\left[z\frac{\sum_jx_{P i,j}
                              (U_j-\widehat U_j(d))}{\sqrt{Y_t}}\right]\right|
                               \gtrsim_\eta\tau^{-1/4}t^{-1/2+2\eta}.
                                                                    \tag{3}
$$
确实平均 $z$ 的行指标仍只需无报告时的两份真实过去，故消矩均方误差相同。重行截断只用 $\mathcal E_t |\widehat z(d)|^2$，删小项用 $(q,-q')$ 上的标量凸比较。此处 $a_*$ 表幅度档，与 $a_i^P$ 的含义不同。

由输入交换不变性，(3) 中的 $U$ 换成单份 $q$ 后只差因子 $\sqrt2$，因 $z$ 是无序对的函数。**做格柱比较时使用这一个输入**，其后验边缘正关联。具体地，[独立替身](stripcross.md#用独立小盒比较尾部)的每柱范数仍按单份先验支付；门槛 $H=t^{-1/2+3\eta}(1+\sigma)$ 由端点 $\widehat z(d)$ 和各柱的条件方差和控制。故不同柱的协方差必须承担[共同响应 (1)](stripcross.md#结论)。同一份 $q$ 的后验协方差逐项非负，且由[和与差](twinscan.md#先验和速率)至多 $R_{jk}(d)$，后者均值为原图二点。因而[从跨盒到远处](stripcross.md#从跨盒到远处)也可照用。最后以[稀疏行](stripmass.md#利用稀疏行)删除较小的值，就得到[同一薄层终点 (1)](stripmass.md#结论)的必要下界，其中以 $R_{jk}(d)$ 替代 $C^B_{jk}$。这是对两个输入的和报告所得的新历史所作的估计。
