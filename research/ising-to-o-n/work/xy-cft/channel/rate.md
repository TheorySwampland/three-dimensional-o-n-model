# 盒壁应变方差的伸缩对数上界

**条件定理，研究推导待复核。** 三维最近邻自由 XY，$\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。取固定支在 $Q_r$ 内的**最近邻键余弦多项式** $F$，满足[类别二](../../ward/parity.md#三类块)的无迹二阶张量空间对称性，记
$$
          U_N=(2N+1)^{-3/2}\sum_{x\in Q_N}\tau_x F,\qquad
          B_N=E[U_N\mid s_{Q_N^c}],\qquad \eta_N=E B_N^2.
$$
则存在 $c,C>0$ 使
$$
                 \boxed{\quad
                  \sqrt{\eta_N}\le C\exp(-c\sqrt{\log(2N)}) .
                 \quad}                                             \tag{1}
$$
特别适用于[两枚轴向应变](axis.md)。这比[严格小量](stress.md)有速率，尚未给出 $N$ 的固定负幂。直接的面对角余弦差不是最近邻键多项式。

## 选择相近的一段尺度

反证，假设 (1) 不成立。由[盒壁项消失](stress.md#可处理的局部读数)已有 $\eta_N\to0$。令 $\gamma\downarrow0$，$0<\gamma<1/16$，记
$$
        a_n=e^{-\gamma\sqrt{\log n}}
                    \max\{1,\max_{j\le n}e^{\gamma\sqrt{\log j}}\sqrt{\eta_j}\}.
$$
这些序列满足[归一化条件 (1)](self.md#设置)，常数一致，因为
$\sqrt{\log n}-\sqrt{\log m}\le\sqrt{\log(n/m)}$。对每个 $\gamma$，最大值无界，选一列趋于无穷的纪录 $N=N(\gamma)$，使 $a=a_N=\sqrt{\eta_N}$。于是 $a\to0$。取 $k$ 为最接近 $a^{-8}$ 的奇数，$n=\lfloor N/k\rfloor-2r-4$。则 $k,n\to\infty$，$\log k\le8\gamma\sqrt{\log N}+o(1)$，且
$$
              1\ge\sqrt{\eta_n}/a_n,\qquad
              a_n/a\le\exp\{\gamma(\sqrt{\log N}-\sqrt{\log n})\}
                              =1+o(1).                              \tag{2}
$$
最后一步将平方根差写成 $\log(N/n)$ 除以两平方根之和即可。

按[盒壁阵列](self.md)的间距 $l_n=2n+2r+4$，把 $k^3$ 个 $Q_n$ 居中排入 $Q_N$。$U_i,B_i$ 表平移后的 $U_n,B_n$。置
$$
       b=\left(\frac{2n+1}{2N+1}\right)^{3/2},\qquad
       A=\frac b a\sum_i B_i,\qquad
                  \mathcal E=\sigma(s_{Q_N^c}).
$$
有 $k^{3/2}b=1+o(1)$。遗漏的中心至多为 $C_r k N^2$ 个，因此由平方和界
$$
       \left\|U_N-b\sum_i U_i\right\|_2\le C_r\sqrt{k/N}=o(a),\qquad
              \|B_N/a-E[A\mid\mathcal E]\|_2=o(1).
$$
第二式用投影嵌套。另一方面，按[不同小盒的真实协方差](self.md#预测在自己的单位上成为白噪声)，$B_i$ 之间的非对角绝对行和至多 $C_r/n$。故
$$
              E A^2=(1+o(1))\eta_n/a^2+o(1)\le1+o(1).
$$
左侧至少为 $1-o(1)$，因为 $B_N/a$ 的二阶范数正好是一。遂有
$$
               \eta_n/a_n^2\to1,\qquad
               a_n/a\to1,\qquad \|B_N/a-A\|_2\to0 .                 \tag{3}
$$

## 只在中央小盒倾斜

取指标单位立方的中间边长 $1/4$ 的立方体，选取其中全部索引为 $I$，令
$$
                A_0=\frac b a\sum_{i\in I}B_i,\qquad
                   H=\frac b a\sum_{i\in I}U_i,\qquad Z=B_N/a .
$$
由 (3) 及[归一预测的高斯极限 (4)](self.md#预测在自己的单位上成为白噪声)，
$$
                    (A_0,Z)\ \Longrightarrow\
                (G_0,G),\qquad
           E G_0^2=E G_0G=4^{-3},\qquad E G^2=1 ,
$$
其中极限是中心高斯，$A_0$ 有全部固定参数的一致实指数矩。取任意固定实 $t$。让 $\mathcal G$ 为全部小盒的共同外部，故 $Z$ 可测于 $\mathcal G$。按[许多小盒的实倾斜 (2)](moderate.md#单盒的对数余项)，
$$
           \left\|\frac{E[e^{tH}\mid\mathcal G]}{E e^{tH}}
                         -\frac{e^{tA_0}}{E e^{tA_0}}\right\|_1\to0 .
$$
这里 $\theta=tb/a=O_t(k^{-11/8})$，$k^{3/2}|\theta|a_n$ 有界。故以原始读数 $e^{tH}$ 倾斜后，$Z$ 的律趋于 $N(t4^{-3},1)$。

然而 $tH$ 只在 $Q_{N/2}$ 内使用原来的固定键多项式，每格系数至多 $C_t N^{-3/2}/a\le N^{-1}$，最后一步对每个固定 $t$ 及充分大 $N$ 成立。由[有号近邻键的共同远端上界 (1)](bond.md#结论)，$Z$ 的各倾斜律被同一份概率乘以统一常数支配。选择任意多个相隔足够远的固定 $t$，在实轴上用互不交的区间检验其极限，正如[不能共同支配平移的正态律](translate.md#共同支配下不能有非平凡高斯平移)，得到矛盾。故 (1) 成立。
