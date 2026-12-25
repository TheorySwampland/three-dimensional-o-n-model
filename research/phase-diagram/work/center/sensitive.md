# 单独核算二次谐波探针的有效信息

**研究推导，待复核。** 用[两轴同强的易平面图](weaker.md)及[二值探针](probe.md)的记号。外场 $h X$、易平面项 $s(X^2+W^2)$，$0<h\le1$、$0\le s\le1$，三维偶周期立方图，体积 $V$。写
$$
      F_i=X_i^2-W_i^2,\qquad A=\mu F_i,\qquad M=\mu X_i .
$$
无记录和有记录的平均分别用 $\mu$ 和 $\mathbb E$。以下的 $o_V(1)$ 在固定各正参数后取，$h$ 在正紧区间上时一致。常数只依赖模型参数的固定范围、维数和探针常数。

## 两种强度

保留[原探针族](probe.md#球面单点幂)并添上 $F$。二值组中以 $F$ 为信号的组单独计强度 $b$，其余组及稀疏 $Y$ 高斯记录的合计强度记作 $p$。设 $p+b\le 1/2$，后验均值用帽号。则
$$
    \mathbb E|\widehat F_i-A|^2
        \le C\big[M\sqrt{p+b}+(p+b)^{2/3}\big]+o_V(1).              \tag{1}
$$
对族内任意测试 $Z$，$0<r\le1/2$，还有
$$
 \boxed{\quad
    \mathbb E|\widehat Z_i-\mu Z_i|^2
       \le C\left[r+\frac{p\sqrt D+
                          b(M\sqrt D+D^{2/3})}{r^2}\right]+o_V(1),
                 \qquad D=p+b+r^2 .
         \quad}                                                     \tag{2}
$$
若 $b=0,\ \sqrt p\le r\le1/2$，用 (2) 作回代，在只读取普通组后得到
$$
 \boxed{\quad
     \mathbb E|\widehat F_i-A|^2
        \le C\left[
               M^2r+r^2+\frac p r
                       \left((p/r^2)^{1/3}+M^{1/3}+r^{1/9}\right)
                         \right]+o_V(1).
       \quad}                                                       \tag{3}
$$
同强度的信号若不作区分，末项为 $p/r$。这里不要求 $F$ 与记录有特定关联符号。

### 低频

$F$ 的梯度次高斯界由[单点二次式](dilate.md)得到。写 $K^0_{ij}=\mu W_iW_j$。由[逐行比较 (2)](factor.md#子式)及 $H_{2i,j}\le2M K^0_{ij}$，
$$
             |\operatorname{Cov}_\mu(F_i,F_j)|
                 \le C[M^2 K^0_{ij}+(K^0_{ij})^2] .                 \tag{4}
$$
因此常数模式的方差为 $O(1/(hV))$，可以将 $F$ 直接加入原族。

取边长在 $1/r$ 至 $3/r$ 的长方体分块，块平均投影记作 $Q$。有
$$
       V^{-1}\mathbb E\|Q(\widehat F-A)\|^2
                            \le C(M^2 r+r^2)+o_V(1).
$$
对 $K^0$ 用非零频率的 $C/|k|^2$ 界及零频率的 $M/h$，按块平均求和。对逐项平方的核用 Fourier 卷积。给出细节，格频代表取在 $[-\pi,\pi)^3$，模长取环面距离，归一计数为 $V^{-1}$。在非零输出频率 $k$，去掉输入零频率项后的卷积至多 $C/|k|$。对 $|l|\le |k|/2$ 先按 $l$ 求 $1/|l|^2$ 的和，对 $|k-l|\le |k|/2$ 同理。两者之外且 $|l|\le 2|k|$ 直接计数，更远用 $C/|l|^4$ 求和。输入零频率的贡献至多 $C/(h V|k|^2)$。输出零频率按 $\sum_j(K^0_{ij})^2\le M/h$。一个块的归一平均乘子模至多一，平方积分至多 $C r^3$，故在 $|k|\le r$ 直接求和，外侧用各核在 $|k|=r$ 的上界，即得所称估计。后验均值只需条件 Jensen。一般 $Z$ 的同一低频费用为 $C r+o_V(1)$。

### 互信息

先不区分两种强度，设 $d=p+b$。对 $I-Q$ 用[普通高频界 (3)](probe.md#记录)，当 $r\ge\sqrt d$ 时费用为 $C d/r+o_V(1)$。取 $r=\min(d^{1/3},\sqrt d/M)$，合入低频得 (1)。$d$ 不充分小时可放大常数。

对 (2) 再加一组强度 $r^2/4$ 的 $Z$ 探针，在互信息链式估计的普通组和高斯记录处仍按总强度用[普通估计 (2)](probe.md#记录)，故这些项除以体积至多 $C p\sqrt D+o_V(1)$。在每个旧 $F$ 探针处，用 (1) 替代同一行的后验方差，故贡献合计至多 $C b(M\sqrt D+D^{2/3})+o_V(1)$。除以 $r^2$ 即给 $I-Q$ 部分的代价，加上一般 $Z$ 的低频是 (2)。若应用 (1) 时强度略大于其列出的范围，离零有界可直接用读数界。

最后在 $b=0$ 时加一组强度 $r^2/4$ 的 $F$ 探针，$r\ge\sqrt p$。这次计算互信息时所有旧记录都是普通组。在估计每个旧输出时的后验方差时，(2) 中的专门强度为 $r^2/4$，右侧的自由尺度改取
$$
             r'=\min\left\{r,\ (p r+M r^3+r^{10/3})^{1/3}\right\}.
$$
故 $D\le C r^2$，(2) 的上界为 $C r[(p/r^2)^{1/3}+M^{1/3}+r^{1/9}]+o_V(1)$。照 (2) 再除以 $r^2$ 计入高频，低频用 $F$ 自身的 (4)，得到 (3)。


## 正常端点上去掉一次粗界

用[弱轴旋转](weaker.md#低频保留实际二次谐波)的稀疏高斯记录，现无额外探针。令 $N\ge4$，$\ell=\log(2/h)$，$h\le p\le1/2$，$t=h/p$，记
$$
       m_i=\langle X_i\rangle,\qquad A_i=\langle X_i^2-W_i^2\rangle,
       \qquad K_{ij}=\langle W_i W_j\rangle,\qquad H_{ij}=H_{ij}^{h\mathbf1}.
$$
尖括号为给定记录后的期望，$S$ 是抽中的位置，$a_{ij}=h\mathbf1+t(\mathbf1_S+e_i+e_j)$ 对 $i\ne j$。取 $0<\kappa\le1/2$。以下 $\sum'$ 限于 $i\ne j$、$i,j\notin S$，
$$
      \kappa M\le m_i,m_j\le M/\kappa,\qquad
      K_{ij}\le\kappa^2 M^2/4,\qquad b_i^{a_{ij}}\le C_0 M/\kappa .
$$
$C_0$ 可取任意预先指定常数。写 $B_*=\mathbb E A_i^2$，有限图上不依赖点的选择。则
$$
 \boxed{\quad
 \frac{hM}V\mathbb E\sum' R_{ij}^{a_{ij}}
   \le C\kappa^{-4}\left[
       \frac h{M\sqrt p}+\ell\sqrt p\,(B_* M^2 A)^{1/4}
                         +M^2(\sqrt{t M A}+tM)
                      \right]+o_V(1).
        \quad}                                                      \tag{5}
$$
这里作为上界的 $\kappa^{-4}$ 已够用，没有优化。$B_*$ 可用 (3) 加 $A^2$ 控制。它同时与 $A$ 出现，原因是两个端点按不同方式求和。

取[后验大谱 (2)](../anisotropy/spectral.md#结论)中的分解 $K=L+D$，$D\succeq0$，$d_i=D_{ii}$。它给
$$
  V^{-1}\mathbb E\left[\sum_{ij}|L_{ij}|^2+
                       p^{-3/2}\ell^{-2}\sum_i d_i^2\right]
                              \le C p^{-1/2}+o_V(1).
$$
该处以各向同性写出，这里逐项说明所用输入。$W$ 未受场，条件均值为零，$W$ 无条件协方差由梯度高斯支配及零模 $M/h$ 控制。用普通 $W$ 二值组与 $Y$ 记录的互信息，对 $P_r$ 大谱的迹控制正是[弱轴图中的同一截断](weaker.md#二值探针下的谱估计)。其余只需未记录时低频 $W$ 每点次高斯及有界对角，同样由上述输入得到。故该处将投影谱估计转为全矩阵及保留对角的证明不变。

由实场比较及强制标签，$M_{ij}^{a_{ij}}\ge m_i m_j-2K_{ij}\ge\kappa^2M^2/2$，且 $H_{ij}^{a_{ij}}\le 2 b_i^{a_{ij}} K_{ij}$。于是 $K_{ij}\le2|L_{ij}|$ 的项用 $M R_{ij}^{a_{ij}}\le C\kappa^{-4} K_{ij}^2/M$ 即得 (5) 第一项。余下用
$$
         M R_{ij}^{a_{ij}}\le C\kappa^{-3}K_{ij}H_{ij}^{a_{ij}},
                   \qquad K_{ij}\le 2\sqrt{d_i d_j}.
$$

先用 $H_{ij}$ 代替 $H_{ij}^{a_{ij}}$。按 $h\sum_j H_{ij}=A_i$，一端有
$$
              \frac hV\mathbb E\sum' d_i H_{ij}
                           \le C\ell\sqrt{B_* p}+o_V(1).
$$
在另一端记 $C_j=h\sum_{i:\,(i,j)\ {\rm 保留}} H_{ij}$，这里的保留指上面列出的条件。由 $H_{ij}\le 2m_i K_{ij}$ 及 $h\sum_i K_{ij}=m_j$，
$$
       0\le C_j\le 2M^2/\kappa^2,\qquad V^{-1}\sum_j\mathbb E C_j\le A .
$$
因此
$$
              \frac hV\mathbb E\sum' d_j H_{ij}
                         \le C\kappa^{-1}\ell M\sqrt{A p}+o_V(1).
$$
对两端取几何平均就得到 (5) 中项。

最后有
$$
         \frac hV\mathbb E\sum_{i\ne j}
                 |H_{ij}^{a_{ij}}-2 H_{ij}|
                          \le C(\sqrt{t M A}+t M).                  \tag{6}
$$
确实先完整给定强平面外的坐标，在这份条件圆周图上以横线表示均值及标签。给定这些坐标，$S$ 仍为独立抽样，且 $\bar H_{ij}^{e_k}\le2\bar K_{ik}\bar K_{ij}\le2\bar K_{ij}$。故 $\bar H_{ij}^{a_S}$ 对抽样的均值是 $2\bar H_{ij}$，方差至多 $2 t\bar K_{ij}\bar H_{ij}$。新增两个端点至多增加 $4t\bar K_{ij}$。先取绝对值上界再按 $S$ 及稀疏读数条件平均，最后对指标求和用 Cauchy，按 $h\sum_j\mathbb E\bar K_{ij}=M$ 及 $h\sum_j\mathbb E H_{ij}=A$ 即得 (6)。乘以 $K_{ij}$ 时只用保留项上的 $K_{ij}\le M^2$，得到 (5) 末项。

## 场较大的一段只剩特定第二端点

以 $u\downarrow0$ 为尺度，取 $\epsilon=10^{-6}$，$\delta=u^\epsilon$。以下假设在所用有限图上
$$
   u\delta\le M\le 2u,\qquad
        A\le 2u^4,\qquad
          u^{40}\le h\le M u^{18}/\delta .
$$
选取 $t=M u^8\delta,\ p=h/t\le u^{10}/\delta^2$，令 $\kappa=\delta^8$。定义 $\mathcal P$ 为所有满足下列条件的有序对：
$$
 \begin{gathered}
   i\ne j,\quad i,j\notin S,\quad
        \kappa M\le m_i\le M/\kappa,\quad b_i^{a_{ij}}\le C_0 m_i,\\
       M^3\delta^{256}\le m_j\le M^3\delta^{-256},\qquad
                M^2\delta^{64}\le K_{ij}\le M^2\delta^{-512}.
 \end{gathered}
$$
$C_0$ 取固定充分大。对这些图有
$$
 \boxed{\quad
    \frac{hM}V\operatorname{Var}_\mu\sum_iY_i^2
              \le C u^8\delta+
                  \frac{C hM}V\mathbb E\sum_{(i,j)\in\mathcal P}
                                    R_{ij}^{a_{ij}}+o_V(1).
         \quad}                                                     \tag{7}
$$
在此场段，原估计中第一端点异常、第二端点异常、两端都正常的大谱均可能给出 $p/M^2$ 或 $M^2 p/u^4$，在所写幂次上过大。式 (7) 只转移问题，不声称已消去最后的有序对。

### 第一端与对角

按[旋转后强制两点](weaker.md#低频保留实际二次谐波)只须估
$$
       \frac MV \mathbb E\left[t\sum_{i\notin S}D_i^{a_{ii}}
                      + h\sum_{i\ne j,\ i,j\notin S} R_{ij}^{a_{ij}}\right].
$$
以 $P_0=p M^{-4}\ell$ 记[后验尾 (3)](weaker.md#二值探针下的谱估计)的费用。$m_i\le\kappa M$ 的概率至多 $C P_0+o_V(1)$。当 $m_i\ge M/\kappa$ 时由同一上尾积分，
$$
       \mathbb E[m_i\mathbf1_{\{m_i\ge M/\kappa\}}]
                         \le C M\kappa^3 P_0+o_V(1).
$$
对所有上述第一端点，用[划分端点 (6) 至 (10)](../anisotropy/modulus.md#两个抽样上尾)的同一算法，费用至多
$$
                C\kappa M^2\ell P_0+C h^5+o_V(1).
$$
确实对角按 $M(m_i+t\ell+\epsilon_i)$，非对角按 $C M\ell m_i$ 及该处的可积余项，此时 $t\ell\ll \kappa M$。其中 $\epsilon_i$ 是该文的抽样上尾误差，$\mathbb E\epsilon_i^2\le C h^{20}$。对其余第一端再删去 $\epsilon_i>\kappa M$，费用 $O(h^5)$，留下 $b_i^{a_{ij}}\le C_0 m_i$ 对所有 $j$ 同时成立，$b_i^{a_{ii}}$ 也一样。

留下的对角用 $D_i^{a_{ii}}\le C/m_i^2$。若 $m_i\ge M/2$，总计至多 $C t/M$，其余用 $C(t/M)\kappa^{-2}P_0+o_V(1)$。上述代价均在 (7) 第一项内，因为 $p/M^2\le u^8\delta^{-4}$，$P_0\le u^6\delta^{-6}\ell$，且 $\ell\le C\log(2/u)$。

### 正常且小的相关

当 $\kappa M\le m_j\le M/\kappa$ 且 $K_{ij}\le \kappa^2 M^2/4$，按 (5) 处理。在 (3) 取 $r=u^{4+1/6}$，得到
$$
        B_*\le C u^{6+1/6}\delta^{-2}+o_V(1).
$$
故 (5) 中项至多 $C \ell u^{8+1/24}\delta^{-34}+o_V(1)$，其余项也不超过 $C u^8\delta+o_V(1)$，这里 $h/(M\sqrt p)=\sqrt{ht}/M\le u^{13}$。

### 其余的对

简记 $H^*_{ij}=H_{ij}^{a_{ij}}$、$R^*_{ij}=R_{ij}^{a_{ij}}$、$A_i^\circ=M_{ii}^{a_{ii}}$。用[第一端点的二阶主子式](../anisotropy/modulus.md#有限体积的目标)，
$M_{ij}^{a_{ij}}\ge c A_i^\circ m_j/m_i$。结合
$H^*_{ij}\le C m_i K_{ij}$ 及[另一个上界](coarse.md#按点选择尺度) $H^*_{ij}\le b_j^{a_{ij}}/2$，有
$$
 \begin{aligned}
    M R^*_{ij}&\le C\kappa^{-1} K_{ij}^2/m_j,\\
    M R^*_{ij}&\le C\kappa^{-2}(M^3/m_j)
                                      K_{ij}H^*_{ij}/A_i^\circ,\\
    M R^*_{ij}&\le C\kappa^{-2} K_{ij}/M .
 \end{aligned}                                                      \tag{8}
$$
这里 $A_i^\circ\ge m_i^4$，最后一式在主子式下界中保留 $b_j^{a_{ij}}$ 后约去。行和 $h\sum_{j\notin S,j\ne i} H^*_{ij}\le C A_i^\circ$ 用[该文 (13)](../anisotropy/modulus.md#划分端点)，因为 $t\le m_i^3$。

若 $m_j<M^3\delta^{256}$，由 (8) 第三式及 $h\sum_i K_{ij}=m_j$，费用至多 $C\kappa^{-2} M^2\delta^{256}P_0+o_V(1)$。余下 $m_j\ge M^3\delta^{256}$。若 $K_{ij}<M^2\delta^{64}$，由已处理的正常一节可限于 $j$ 异常，故用 (8) 第一式及列和，费用至多 $C\kappa^{-1} M^2\delta^{64}P_0+o_V(1)$。现在把 $K_{ij}\le2|L_{ij}|$ 的项用同一第一式删去，费用至多
$$
       C\kappa^{-1}\delta^{-256}\frac{h}{M^3\sqrt p}+o_V(1).
$$
上面各项均在 (7) 许可范围内。

最后 $K_{ij}\le2\sqrt{d_i d_j}$。取任何子集，使其上 $m_j\ge m_*>0$、$K_{ij}\ge K_*>0$，记子集和为 $\sum''$。由 (8) 前两式，留下 $K_{ij}$ 的一份给列和，另用 $K_{ij}\le 4d_i d_j/K_*$，得
$$
 \begin{aligned}
  \frac{hM}V \mathbb E\sum'' R^*_{ij}
   &\le \frac{C\kappa^{-3/2}}{K_*}\sqrt{\frac{M^3}{m_*}}\,
           \left(\frac hV\mathbb E\sum''\frac{H^*_{ij}}{A_i^\circ}d_i^2\right)^{1/2}
           \left(\frac hV\mathbb E\sum''\frac{K_{ij}}{m_j}d_j^2\right)^{1/2}\\
   &\le C\kappa^{-3/2}\sqrt{M^3/m_*}\, p\ell^2/K_*+o_V(1).
 \end{aligned}
$$
取 $m_*=M^3\delta^{-256},\ K_*=M^2\delta^{64}$，及 $m_*=M^3\delta^{256},\ K_*=M^2\delta^{-512}$，两次均有 $O(u^8\delta)+o_V(1)$。故只剩 $\mathcal P$，得 (7)。其中一个仍允许的数量级是 $m_i\asymp M$、$m_j\asymp M^3$、$K_{ij}\asymp M^2$，按目前的逐项上下界还需排除大批此类对同时出现。
