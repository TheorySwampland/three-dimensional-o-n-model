# 平均删去一位的外微分估计

**有限维定理，研究推导待复核。** 对[符号交错差](../hodge/cube.md#矩阵)给出删位递推。从整张表一直删到固定阶数，只需控制每份剩余表中给定实际位串的后验协方差。矩阵交叉项保留符号。取 $j=5$ 用于[全列选择](symbol.md)，取 $j=4$ 适用于[平面三扇区](../hodge/bit.md)。

## 条件和结果

设 $S$ 为 $n$ 个位置，给定任意信号后，$b_i=\pm1$ 条件独立，均值 $U_i$ 满足 $|U_i|\le a\le1/2$。$p_A$ 是任意 $A\subset S$ 位的实际联合律。定义
$$
       q_i=\frac{b_i}{1+b_i U_i},\qquad
       C_A(b_A)=\operatorname{Cov}\big((q_i)_{i\in A}\mid b_A\big),
       \qquad \sigma_A=\|C_A\|_{\rm op}.
$$
信号后验只使用 $A$ 上的位。$w$ 为 $j$ 次交错表，$w_I$ 只读 $I$ 外的各位。范数用 $p_S$，指标集按递增顺序求和。令
$$
       \mathcal L_{j,S}(w)=
          \sum_{|K|=j-1} E\left[\sigma_{S\setminus K}
                                       \sum_{i\notin K}|w_{iK}|^2\right].
$$
以下 $C_j$ 只依赖正整数 $j$。构造从 $S$ 到 $S\setminus\{i\}$ 的线性映射 $P_i$，满足 $P_i d=dP_i$ 以及
$$
 \boxed{\quad
       \sum_{i\in S}\|P_i w\|_{j,p_{S\setminus i}}^2
                \le (n-j)\|w\|_{j,p_S}^2+C_j\mathcal L_{j,S}(w).
        \quad}                                                      \tag{1}
$$
记 $s_m=\max_{|A|=m,b_A}\sigma_A(b_A)$。以 $\Lambda_j$ 表从 $j-1$ 到 $j$ 次交错差的最小非零奇值平方，则
$$
       \boxed{\quad
             \Lambda_j(p_S)^{-1}
                  \le 4 n^2 \exp\left(C'_j
                          \sum_{m=1}^{n-j+1}\frac{s_m}{m+j-1}\right).
              \quad}                                                \tag{2}
$$
空表的逆奇值按零计。故只要右侧的和为 $O(\log(2n))$，就有多项式下界。还可只对指定的闭源使用[真实平均](#只看一枚源)，甚至只对[两枚具体方向](#两枚方向和一行平方和)作后验计算。没有假定模型的后验自动具有这些上界。

## 删位同伦

在 $S$ 上定义
$$
          (h_i w)_K=(b_i-m_{i,K})w_{iK},\qquad
          m_{i,K}=E[b_i\mid b_{S\setminus(K\cup\{i\})}],
               \qquad P_i=1-dh_i-h_i d .
$$
若 $i\in K$，该项直接置零。显然 $\|h_i w\|_2\le2\|w\|_2$，并有 $P_i d=dP_i$。$P_i w$ 含 $i$ 的分量为零。下面核对其余分量只读其余位。

固定 $J$，$i\notin J$，对每个 $k\in J$ 写 $K=J\setminus\{k\}$，$\varepsilon_{k,J}$ 为把 $(k,K)$ 排到 $J$ 的符号。给定 $b_{S\setminus(\{i,k\}\cup K)}$，令两位 $b_i,b_k$ 的条件概率为 $p_{st}$，边缘为 $\pi_i(s),\pi_k(t)$，条件均值为 $\mu_i,\mu_k$，条件协方差为 $c_{ik}$。由二值回归，
$$
      m_{i,K}=\mu_i+\frac{c_{ik}}{1-\mu_k^2}(b_k-\mu_k).
$$
在 $P_iw$ 中合并对 $k$ 的两项差分，得到
$$
 \begin{aligned}
     (P_i w)_J&=\overline w_{i,J}+
                           \sum_{k\in J}\varepsilon_{k,J} V_{i,k,K},\\
     \overline w_{i,J}&=E[w_J\mid b_{S\setminus(\{i\}\cup J)}],\\
     V_{i,k,K}&=\frac{c_{ik}}{1-\mu_k^2}
                   \sum_{t=\pm1} \pi_k(-t)\, w_{iK}|_{b_k=t}.
 \end{aligned}                                                     \tag{3}
$$
确实只含 $i$ 差分的项为 $w_J-(b_i-\mu_i)\partial_i w_J$，正是第一项。余下的差分为 $\partial_k((m_{i,K}-\mu_i)w_{iK})$ 乘排序符号。$\partial_k$ 是端点差除二，故这里出现的是**反号边缘**。于是 $P_i w$ 可在剩余表上使用，必要时仍把它看成原表中对 $i$ 恒定的表。第一项的平方和恰为
$$
        \sum_i\sum_{J\not\ni i} E|\overline w_{i,J}|^2
           =(n-j)\|w\|_2^2-\sum_i\sum_{J\not\ni i}
                                    E[(1-\mu_i^2)|\partial_i w_J|^2].
$$

## 两枚方向和一行平方和

固定 $K$，在已给出 $b_{S\setminus K}$ 时记 $C=C_{S\setminus K}$。由[同一个后验的二点式 (2)](../hodge/posterior.md#公式)，$s=b_i,t=b_k$ 时
$$
                       C_{ik}=\frac{c_{ik}}{16p_{st}^2}
                                  \quad(i\ne k).                    \tag{4}
$$
直接验证时，给定两位以外的资料，后验中 $q_i$ 的均值为 $s\pi_k(t)/(2p_{st})$，$q_k$ 同理，乘积的均值为 $st/(4p_{st})$，相减即得。$C$ 半正定，且 $C_{ii}\le C_*a^2$，因为给定 $b_i$ 后 $q_i$ 只在长 $O(a)$ 的区间中变化。于是逐次实际赋值有
$$
                 \sum_{k\ne i}|C_{ik}|^2\le C_{ii}\|C\|_{\rm op}
                                   \le C_*a^2\|C\|_{\rm op}.        \tag{5}
$$

把 $\overline w_{i,J}$ 同 $V_{i,k,K}$ 的积按 (3) 写回真实两位分布。吸收 $\varepsilon_{k,J}$ 后，得到 $w_{kK}(s)w_{iK}(t)$ 的系数为
$$
      \frac{c_{ik}\pi_i(s)\pi_k(-t)}{(1-\mu_k^2)p_{st}}
                    = C_{ik}\,4\pi_i(s)\frac{p_{st}}{\pi_k(t)} .
$$
对复表取第一因子的共轭。令 $\widehat\pi_i(s)=p_{st}/\pi_k(t)$，它是给出 $S\setminus(K\cup\{i\})$ 后该位为 $s$ 的概率，故在固定 $K,b_{S\setminus K}$ 时不随 $k$ 改变。又
$$
           |\widehat\pi_i(s)-\pi_i(s)|=
                           |c_{ik}|/(4\pi_k(t))\le C_* |C_{ik}|.
$$
因而上述系数等于 $4\widehat\pi_i(s)^2 C_{ik}+O(|C_{ik}|^2)$。记 $v_i=w_{iK}$，$\widetilde v_i=4\widehat\pi_i(b_i)^2 v_i$。交叉项中求和的主项就是 $2\Re\langle v,C\widetilde v\rangle$ 减去非负的对角贡献。余项用 $2|v_i v_k|\le |v_i|^2+|v_k|^2$。

最后，(3) 中 $V$ 的平方先按 $k$ 求和至多付 $j$。再对给定的两位外资料，$\pi_k(-t)\le3\pi_k(t)$，故
$$
               |V_{i,k,K}|^2\le C_* |c_{ik}|^2
                            E[|w_{iK}|^2\mid b_{S\setminus(\{i,k\}\cup K)}].
$$
把条件取回，用 $|c_{ik}|\le16|C_{ik}|$。于是 (1) 右侧可用下式**替换** $C_j\mathcal L_{j,S}(w)$，
$$
   \mathcal D_{j,S}(w)=\sum_K E\left[
      2\Re\langle v,C\widetilde v\rangle+
               B_j\sum_{i\notin K}|v_i|^2\sum_{k\ne i}|C_{ik}|^2\right]
    -\sum_i\sum_{J\not\ni i} E[(1-\mu_i^2)|\partial_i w_J|^2] .
                                                                    \tag{6}
$$
$B_j$ 为充分大的常数。第一项只对两枚指定方向作后验配对，允许改为两个二次型之和。由 (5) 和 $\|\widetilde v\|\le4\|v\|$ 即得原来的 (1)，没有产生 $n$ 倍的行绝对值代价。

两个方向都可以在读本位以前确定。具体令 $v'_i=(1-m_{i,K}^2)v_i$。在 (6) 中将 $\widetilde v$ 换为 $v'$、末项系数一降为一半、增大 $B_j$ 即可。事实上，固定两位外资料时，
$$
      E[\overline{v_k} C_{ik}v'_i\mid\text{两位外资料}]
        =\sum_{s,t}\frac{c_{ik}p_{-s,t}}{4\pi_k(t)^2}
                                     \overline{v_k(s)}v_i(t).
$$
原交叉主项在同一求和中把 $p_{-s,t}/\pi_k(t)$ 换成 $\pi_i(s)$。两系数的差为 $s\mu_i+O(|c_{ik}|)$。后项已由行平方和支付，前项对 $s$ 求和给 $2\mu_i\overline{\partial_i v_k}$。用二次不等式把差分平方放进末项，每个 $\partial_i w_J$ 至多使用 $j$ 次，余下仍为行平方和费用。此版两个方向都只读 $K$ 和本位以外的报告。

## 只看一枚源

取 $dw=0$。随机均匀无放回删位。每步都在留下的位上用它们的实际边缘，给出的位数为 $r$ 时记当前集合和形式为 $S_r,w_r$。起初 $S_n=S,w_n=w$，下一步 $w_{r-1}=P_iw_r$。因 $P_i$ 与 $d$ 交换，$w_r$ 一直闭，$w_{j-1}=0$。每步回到全表有
$$
              w_r-w_{r-1}=d(h_iw_r).
$$
沿任意一次排列把右边三角求和就给一枚原函数。为估计费用，定义
$$
           a_r=E_{\rm 顺序}\|w_r\|_2^2,\qquad
           t_r=\frac{(E_{\rm 顺序}\mathcal D_{j,S_r}(w_r))_+}{a_r},
$$
零分母时置零。可用 (6) 的任一版本，或将 $\mathcal D$ 换成 $C_j\mathcal L$。这里的 $w_r$ 可随已删顺序而变，范数仍只按 $p_{S_r}$ 取。由 (1)、(6)，$a_{r-1}\le(1+t_r/r)a_r$，故存在一枚 $(j-1)$ 次表 $\eta$ 满足
$$
             d\eta=w,\qquad
          \|\eta\|_2\le 2n\exp\left(\tfrac12
                       \sum_{r=j}^n t_r/r\right)\|w\|_2 .           \tag{7}
$$
只需对顺序上的原函数取平均，用 $\|h_i\|\le2$ 及每步的二阶均值即可。由于 $t_r\le C_j j s_{r-j+1}$，对所有闭源使用 (7) 就得 (2)。在[每点一位的全列选择](symbol.md#将极点四形式放上立方体)中，只须对给定的 $w=dR\Omega$ 取得 (7) 的多项式上界。此时 $R\Omega-\eta$ 闭，故[准确表的消去](binary.md#符号表上的无损估计)仍可使用。

为说明所需范围，有显式的 $s_m\le C_*m a^2$。所以在[稀疏信号](symbol.md#一枚矩阵)上，取振幅 $N^{-1/4}$ 时，$m\le cN^{1/2}(\log N)^{-1}$ 的一整段在 (2) 的指数中只付 $O(\log N)$。这里用到均值界 $2N^{-1/4}\log N$。剩余较大的子表仍须估计，尤其不能从普通信号的无权平均直接推出 (7) 的加权平均。
