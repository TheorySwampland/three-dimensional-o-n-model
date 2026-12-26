# 完整外部下固定范围无迹模板有严格超过三半的空间幂

**条件定理，研究推导待复核。** 三维自由 XY，$\beta_\chi$。只假设[标准柱曲率](../../os/vector/twist.md)一致有界，不用磁场极限或匹配单环。固定 $r\ge1$，以 $\mathcal C_r$ 表所有支在 $Q_r$、模至多一、内部共同 $O(2)$ 不变、空间上为[类别二无迹张量](../../ward/parity.md#三类块)的实 Borel 读数。包括固定一圈的两个轴向及三个面对角方向，系数作固定放缩即可。记
$$
       U_N(F)=(2N+1)^{-3/2}\sum_{x\in Q_N}\tau_x F,\qquad
                   B_N(F)=E[U_N(F)\mid s_{Q_N^c}].
$$
则存在 $\epsilon_r>0$，使
$$
     \boxed{\qquad
            \sup_{F\in\mathcal C_r}\|B_N(F)\|_2
                               \le C_r N^{-\epsilon_r}.
          \qquad}                                                   \tag{1}
$$
并且，对每一固定格差阶 $d=|\nu|$ 及 $1\le p<\infty$，有某个 $\kappa_{r,p}>0$ 使
$$
     \boxed{\quad
       \left\|\sup_{F\in\mathcal C_r}
                 |E[\Delta^\nu F\mid s_{Q_N^c}]|\right\|_p
                       \le C_{r,p,d} N^{-3/2-d-\kappa_{r,p}} .
       \quad}                                                       \tag{2}
$$
第二式的读数可按实际外部选取。这里没有给出三次幂应力定标。相比[伸缩对数速率](envelope.md)，关键是[条件对数矩的递推](logarithm.md#任意趋于无穷的盒数)不再要求大、小盒的尺度比随预测方差下降而增大到某个指定数字。

## 假定不存在这样的幂

写 (1) 左侧为 $b_N$。已知 $b_N\to0$，只需[单次局部替换](envelope.md#单次局部替换)的定性证明。下面沿 $\gamma\downarrow0$，令 $0<\gamma<\sigma/4$，$\sigma=1/100$。取
$$
                  a_m=m^{-\gamma}\max\{1,\max_{j\le m}j^\gamma b_j\}.
$$
在反设下对每个固定 $\gamma$ 括号内无界。因此可选任意大的纪录 $N$，使 $a=a_N=b_N$，并取 $F_N\in\mathcal C_r$ 使 $\|B_N(F_N)\|_2/a\to1$。取奇数 $k$ 最接近 $\exp(1/\sqrt\gamma)$，$N$ 取足够大使 $\log k=o(\log N)$。设
$$
          n=\lfloor N/k\rfloor-2r-4,\qquad
         a\ge N^{-\gamma},\qquad a_n/a\le (N/n)^\gamma=1+o(1).
                                                                    \tag{3}
$$
总有 $n,k\to\infty$。这里不再需要 $k\ge a^{-8}$。

## 将读数本身换成缓慢增次的多项式

以 $P$ 表[近邻键角矩匹配](local.md)对 $F_N$ 的多项式，取
$$
           L=\left\lceil C_r'\frac{\log(e/a)}
                                      {\log\log(e^e/a)}\right\rceil ,
              \qquad M=\exp(C_r L) .
$$
选择 $C_r'$ 足够大，$C_r$ 也固定足够大。$P$ 次数至多 $C_r L$，系数绝对和及模至多 $M$，且
$$
       \|E[P-F_N\mid s_{Q_r^c}]\|_\infty\le a^3,\qquad
         \|B_m(P)-B_m(F_N)\|_2
                     \le C'_0(a^3+M m^{-1/2}) .                    \tag{4}
$$
第二式对所有 $m$ 成立。在 $Q_m$ 中心距壁至少 $r+1$ 的位置，先用局部条件期望替换差。新读数仍为固定范围的无迹张量，故按[二点五次幂](../../ward/parity.md#三类块)求和只付 $C_r a^3$。其余 $O_r(m^2)$ 项同理付 $C_r M/\sqrt m$。

由 $\log(1/a)\le\gamma\log N$，
$$
        L=o\big(\log N/\log\log N\big),\qquad M=N^{o(1)} .
$$
确实 $\log(1/a)\le\sqrt{\log N}$ 时直接成立，否则分母至少是 $\tfrac12\log\log N$。取有界模板 $F^\circ=P/M$ 及新序列
$$
       d_m=\frac{a_m+C_0 a^3}{M}+C_0 m^{-\sigma},
                  \qquad 1\le m\le N ,
$$
$C_0\ge1$ 充分大。按 (4)，$\|B_m(F^\circ)\|_2\le d_m$。又 $d_m\ge m^{-\sigma}$，$d_l/d_m\le (m/l)^\sigma$ 对 $l\le m$ 成立。因此[归一化高指数尾](tail.md)和[条件对数矩 (1)](logarithm.md#结论)均可用于这一有界模板，常数与本档所取的 $N,L,M$ 无关。此处需将 $P$ 和预测单位一起除以 $M$，并在小尺度上另留 $m^{-\sigma}$。在所用的两个大尺度上，由 (3)–(4)，
$$
     M d_N/a\to1,\qquad
           d_n/d_N\le1+o(1),\qquad
        \|B_N(F^\circ)\|_2/d_N\to1 .                               \tag{5}
$$

## 预测和近乎没有损失

以下 $U_m,B_m$ 均按 $F^\circ$ 计算。居中放入 $k^3$ 个 $Q_n$，中心距 $l_n=2n+2r+4$，各盒的平移用下标 $i$。置
$$
          b=\left(\frac{2n+1}{2N+1}\right)^{3/2},\quad
              A=\frac b{d_N}\sum_i B_i,\quad Z=\frac{B_N}{d_N}.
$$
按[相近尺度的论证](rate.md#选择相近的一段尺度)，有
$$
   \|Z-E[A\mid s_{Q_N^c}]\|_2
                \le C_r d_N^{-1}\sqrt{k/N}=o(1),\qquad
   E A^2=(1+o(1))\|B_n\|_2^2/d_N^2+o(1).
$$
第一项来自遗漏的 $O_r(kN^2)$ 个中心，第二项用各小盒原始和的非对角协方差绝对行和 $O_r(n^{-1})$，且 $n^{-1}d_N^{-2}\to0$。由 (5)，$\|Z\|_2\to1$ 且 $\|A\|_2\le1+o(1)$，故
$$
               d_n/d_N\to1,\qquad
           \|B_n\|_2/d_n\to1,\qquad \|Z-A\|_2\to0 .                \tag{6}
$$
令 $I$ 对应指标单位立方中边长 $1/4$ 的中央立方，$A_0$ 只用其中小盒。按[阵列高斯性 (4)](self.md#预测在自己的单位上成为白噪声)，$(A_0,Z)$ 共同趋于中心高斯，交叉协方差 $4^{-3}$，第二项方差一。$A_0$ 有全部固定参数的一致实指数矩。

## 倾斜与矛盾

现对每个固定实 $t$，在原律上用
$$
               e^{\,\theta\sum_{i\in I} U_i},\qquad
                         \theta=t b/d_N
$$
归一化倾斜。因为 $|\theta|d_n=O_t(k^{-3/2})$，直接用[共同外部上的实倾斜 (8)](logarithm.md#任意趋于无穷的盒数)，得到 $Z$ 在新律下趋于正态 $N(4^{-3}t,1)$。不需要原始未条件化的 $\theta\sum U_i$ 在这个单位上紧。

实际修改仅在 $Q_{N/2}$ 内。其多项式 $P/M$ 外的每格系数至多 $C_t N^{-3/2}/d_N\le N^{-1}$。核对[增长次数的双角正性](local.md#增长次数下的有号倾斜)在此处的范围。Taylor 阶取固定 $h>6$，每个实现所用单项式次数至多 $C_r L$，系数绝对和为 $N^{o(1)}$，项数也为 $N^{o(1)}$。故在[一加单项式的分拆 (5)](bond.md#用只有一个非平凡矩的符号表分解)后，任一单边线性因子的系数模至多
$$
                    \exp[-c_r(\log N)/L]
                               =(\log N)^{-\omega(1)} .
$$
右式表示比每个固定负对数幂都小。每条原键承受至多 $C_r L$ 个这样的因子，原耦合平分后每份至少 $c_r'/L$。在[双角核截断 (2)](bond.md#单边的近似双角正性)中取次数 $\lceil\log(2N)\rceil$，系数矩阵仍严格对角占优，尾小于任意负幂。因此所有固定 $t$ 的外部律被同一份概率乘统一常数支配。任取足够多彼此分离的固定 $t$，所得正态平移违反[共同支配 (2)](translate.md#共同支配下不能有非平凡高斯平移)。反设不成立，证明了 (1)。

## 逐点幂次

沿用[闭合外部下的一张平滑权](derivative.md#一张平滑权)。令 $a=C\log^B(2N)/N$，取其中的分块半径 $\lfloor\sqrt N\rfloor$。固定 $F$ 的二阶范数界中，平滑权的变动误差至多 $C_{r,d}a^{3/2+d}a\sqrt N$，保留项按本页 (1) 至多 $C_{r,d} a^{3/2+d} N^{-\epsilon_r/2}$。在固定 $2p$ 阶用无增益的 $C_{r,d,p}a^{3/2+d}$，插值后仍有正的额外幂。对[全部本盒函数同时取上确界](derivative.md#同时对本盒所有函数取上确界)，仍只多付固定的对数幂，故可选取不依赖 $d$ 的 $\kappa_{r,p}>0$。这给出 (2)。
