# 独立稀疏抽取的整段可见投影具有一致的擦除谱隙

**研究推导，待复核。** 取[小阈值标记](mask.md#结论)的同一模型、任意非空 $S$、$0<u_i\le1/2$、$M=1/\max_i u_i$、$U=\sum_i u_i$。在每处独立选择是否报告，概率为 $u_i$，选择与全体自旋独立。记 $A$ 为所报告的点集，报告 $i$ 时给出固定 $N-2$ 维投影 $z_i$ 的**全部实值**。未报告处只给擦除记号。结果依赖[有限差分投影式](difference.md)及[单行稀有估计的证明](mask.md#不对所有行取并的稀有上界)。

## 结论

三维最近邻，固定 $N\ge3$，$m_*(\beta)=0$。存在只读 $N,\beta$ 的 $C,\gamma>0$，使 $U\le M^\gamma$ 时，在充分大偶周期及原无限体积态上，对任意平方可积读数 $f=f_A(z_A)$ 有
$$
 \boxed{\quad
    \operatorname{Var} f\le C\sum_{i\in S} u_i\,
           E|f_{A\cup i}(z_{A\cup i})-f_{A\setminus i}(z_{A\setminus i})|^2 .
       \quad}                                                       \tag{1}
$$
两次都使用同一份原表。允许在报告后对每个 $z_i$ 分别用独立随机核再处理，并在右侧为共同点保留同一份处理结果。由未报告的概率至少 $1/2$，(1) 的右侧可换为按各个报告的单点条件方差之和乘 $2C$。特别
$$
  E\operatorname{Var}(f\mid z)
          \ge (1-M^{-\delta})\operatorname{Var} f                  \tag{2}
$$
对某个固定 $\delta>0$ 成立。这里给定的是整张原表，条件方差只来自擦除选择及可能的独立处理。原表与擦除记录的最大相关至多 $M^{-\delta/2}$。本页在限制 $U$ 的前提下不要求 $|S|$ 有关于 $M$ 的上界。

## 给定少量任意投影的加权行和

设 $G_{ij}$ 是完整隐圆周的单位二点，$H_i=\sum_j u_j G_{ij}$。有固定 $\eta>0$，$\gamma$ 取足够小时，充分大 $M$ 给
$$
             \Pr(H_i>C_0)\le e^{-M^\eta}\qquad(i\in S).             \tag{3}
$$
这由[单行分离](mask.md#不对所有行取并的稀有上界)直接给出，把中心取 $i$、每个叶点仅保留 $j$ 本身即可。$H_i\le U$。令 $K=\lfloor M^{\eta/3}\rfloor$。对每个 $|B|\le K+1$，有
$$
                   E[H_i\mid z_B]\le C\qquad\text{几乎处处}.       \tag{4}
$$

确实先用角 Ginibre 把 $B$ 上的长度都放到一。给定任何 $\omega_B$，其余自旋的条件律相对原来其余点的边缘密度比至多 $e^{C|B|}$，只涉及入射边。另一方向，$B$ 上的长度全部在 $[1-\rho,1]$ 内的条件概率，给出其余所有自旋后，至少为 $(c\rho^{C_N})^{|B|}$，用球面先验及同一局部边界。改变一个长度时，$G_{ij}$ 的导数绝对值至多两倍入射边总强度，由配分微分即可。因此对 $\rho=c/((1+U)(1+|B|))$，倘若放大后的行和超过 $C_0+1$，则上述近一事件上原行和超过 $C_0$。由 (3) 和两份密度比较，此事在给定 $z_B$ 后的概率至多
$$
            \exp\{ C |B|\log(e+U+|B|)-M^\eta\}.
$$
用 $H_i\le U$ 得 (4)。这里给定的是具体位置上的投影，可取极端值，无须在各个小箱上另作并界。

## 截断的记录

令 $\Delta_i f=f_{A\cup i}-f_{A\setminus i}$，记
$\mathcal D(f)=\sum_i u_i E|\Delta_i f|^2$。先设 $f_A=0$ 于 $|A|>K$。给出整表，按选择的乘积方差界有
$E\operatorname{Var}(f\mid z)\le\mathcal D(f)$。对
$F(z)=E_A f_A(z_A)$，在[投影差分 (1)](difference.md#结论)中取
$c_i=u_i$、$F_i=E_A f_{A\setminus i}$，即
$F-F_i=u_i E_A \Delta_i f$。由 Jensen，
$$
    \operatorname{Var}F
       \le C\sum_i u_i E[H_i |\Delta_i f|^2]\le C'\mathcal D(f).
$$
最后一步因每份非零差分只读至多 $K+1$ 个确定位置上的可见投影，用 (4)。独立的局部随机处理时，条件于全表后各位置的选择及处理结果联合仍为乘积。单点换新时与擦除基准比较，方差仍至多相应的 $u_i E|\Delta_i f|^2$，其余证明相同。

## 补齐全部记录

令 $V=\operatorname{Var} f$，先把 $f$ 中心化。按[标记数量尾](mask.md#用单点漂移补齐数量尾)完全相同的分拆，
$$
 \begin{aligned}
    T&=E[f^2\mathbf1_{\{|A|\ge K\}}]
                         \le C K^{-1}(\mathcal D(f)+U V),\\
    g&=f\mathbf1_{\{|A|\le K\}},\qquad
                 \mathcal D(g)\le C\mathcal D(f)+C U T .
 \end{aligned}
$$
确实选中位置的值按其擦除值加差分上盖，且选择独立，未选中概率至少 $1/2$。边界处仍只需支付擦除值。$V\le\operatorname{Var} g+2T$，因而取 $\gamma<\eta/7$ 即可吸收。$M$ 有界时 $U$ 有界，略去截断并用 $H_i\le U$。这些证明先在充分大偶周期上得到。对有限点集，极限传递可先用连续读数再均方逼近，局部随机处理则先在给定报告后对读数作条件平均并另计处理方差。

## 从单点擦除转到整份报告

将已证 (1) 中的指数记为 $\gamma_0$。对任意中心化原表函数 $g$，写 $\bar g_A=E[g\mid z_A]$，并令选择概率改为 $t u_i$，
$$
                   W(t)=E_t[\bar g_A^2] .
$$
条件投影的正交性给
$E|\bar g_{A\cup i}-\bar g_{A\setminus i}|^2
   =E[\bar g_{A\cup i}^2]-E[\bar g_{A\setminus i}^2]$
于每个确定 $A$。对选择概率这个多重仿射函数求导，再用 (1)，即得
$$
                  W(t)\le C t W'(t).
$$
取 $\gamma,\lambda>0$ 使 $\gamma+\lambda<(1-\lambda)\gamma_0$。则当 $U\le M^\gamma$，$1\le t\le M^\lambda$ 时，有
$t U\le (M/t)^{\gamma_0}$。若 $M/t<2$，上述证明中仅需把未选中概率下界改成 $1-2^{\lambda-1}>0$，且此时总量有界。因此常数仍可一致。积分得
$$
     E[\bar g_A^2]=W(1)\le M^{-\lambda/C}W(M^\lambda)
                                  \le M^{-\lambda/C} E[g^2].
$$
这给由原表到报告的中心化条件期望算子范数。取伴随即得 (2)，独立处理只会降低此范数。这里的 $g$ 也可以是全自旋任意平方可积函数，因为 $\bar g_A$ 仍是报告读数。
