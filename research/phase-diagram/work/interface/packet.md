# 读到净次数以后的一单位荷位置

**研究推导，待复核。** 采用[对称平面记录](../record/tolerance.md)。取 $m_*=0$，$P$ 为没有插入的记录律，$P_i$ 是给次数 $b$ 加 $\delta_i$ 的像测度。它们都与 $P$ 互奇，不同 $i$ 的 $P_i$ 彼此等价。取有限支撑 $f_i\ge0$ 不全为零，写
$$
      M_f=\sum_i f_i r_i e^{\mathrm i\theta_i},\qquad
      S_f=\nu(|M_f|^2)=\frac2N\sum_{i,j}f_i f_j G_\beta(i-j)>0.
$$
固定以 $P_0$ 作为这些 $P_i$ 的共同参考测度，定义
$$
        \psi_i=r_i\sqrt{dP_i/dP_0},\qquad
        \psi_f=\sum_i f_i\psi_i,\qquad
        dQ_f=\psi_f^2\,dP_0/S_f,\qquad
        p_i(z)=f_i\psi_i(z)/\psi_f(z).
$$
这些量的含义是先按 $Q_f$ 取加了一单位荷的次数表 $z$，再按概率表 $p$ 读取该单位的位置。位置标签若读两次，约定给定记录后二次独立。这里的 $P_0$ 表示在原点加一，**不是**原来的 $P$。

## 两个位置

由[亲和度表示](../record/tolerance.md#两点的实现)对两荷同时平移，得 $\langle\psi_i,\psi_j\rangle=(2/N)G_\beta(i-j)$。因此 $Q_f$ 是概率，且
$$
   \boxed{\qquad
       \mathbb E_{Q_f} p_i p_j=\frac{2f_i f_j}{N S_f}G_\beta(i-j),
       \qquad
       \mathbb E_{Q_f}\sum_i p_i^2
           =\frac{\sum_i f_i^2}{\sum_{i,j}f_i f_j G_\beta(i-j)} .
   \qquad}                                                          \tag{1}
$$
任意分组后的两次同组概率也只需在第一式相应组内求和。不同权表还满足
$$
          \mathsf A(Q_f,Q_g)
                    =\frac{\nu(M_f\overline{M_g})}{\sqrt{S_f S_g}} .
$$
特别取边长 $L$ 立方体的指示函数 $f$，(1) 末式是原态中按交叠比例取权的盒磁化率之倒数。因
$$
    \frac1{L^3}\sum_{i,j} f_i f_j G_\beta(i-j)
              =\sum_z G_\beta(z)\prod_{a=1}^3(1-|z_a|/L)_+ ,
$$
当 $L\to\infty$ 时，两次同点概率趋零与 $\beta\in\mathcal D_N$ 等价，不要求 $\mathcal D_N$ 是区间。

## 位置抽回与普通记录

令 $z-i$ 简写保留 $V$、从 $b$ 中减去 $\delta_i$。按 $Q_f$ 抽记录，再按 $p$ 读一个位置 $I$，从该处减去一，则
$$
  \boxed{\quad \mathcal L(z-I)=\frac{T_f}{S_f}P,\qquad
      T_f=\sum_{i,j} f_i f_j r_i r_j R_{\delta_j-\delta_i} .\quad}   \tag{2}
$$
确实，给定 $I=i$ 的未归一密度是 $f_i\psi_i\psi_f/S_f$。其中每个 $\sqrt{dP_i dP_j}$ 的项按 $z\mapsto z-i$ 推前，正给出 $P$ 乘 $R_{\delta_j-\delta_i}$。由[移荷二次式的反集中](small.md#结论)，对每个 $s<\min(1,(N-1)/4)$、$s>0$，有
$$
    \mathbb E_P(T_f/S_f)^{-s}\le C_{N,s},
       \qquad \mathbb E_P(T_f/S_f)^2\le2 .
$$
第二步由[配对矩 (7)](small.md#带净次数的配对矩)及普通磁窗 Lee–Yang 上界 $\nu(|M_f|^4)\le2S_f^2$，后者也由[两荷源稳定性](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)对同一磁窗比较二次和四次系数得到。设 $\widetilde P_f=(T_f/S_f)P$，则对任意记录事件 $A$，
$$
          \widetilde P_f(A)\le\sqrt{2P(A)},\qquad
          P(A)\le C_{N,s}'\,\widetilde P_f(A)^{s/(1+s)}.              \tag{3}
$$
后一项在 $P$ 下对 $(T_f/S_f)^{s/(1+s)}(T_f/S_f)^{-s/(1+s)}$ 用 Hölder。特别地，抽回后的记录和原来的记录有**一致于所有权窗**的双向小概率比较。

## 一次可逆更新

还可从 $\widetilde P_f$ 直接产生式 (1) 的两个位置。在这份普通总荷记录 $z$ 上，以条件概率
$$
             \frac{f_i f_j r_i r_j R_{\delta_j-\delta_i}(z)}{T_f(z)}
$$
选有序对 $(i,j)$，把净次数改成 $b+\delta_i-\delta_j$。由 (2) 的推导，正好是从加荷记录独立读两个位置，再分别从第一、第二个位置减去一。交换两位置不改联合律，故更新可逆。没有说两次减一要在同一张表上接连做。

对任意 $f$，令 $a_f=\sum_i f_i^2/(\sum_{i,j}f_i f_jG_\beta(i-j))$。除了 (1)，还有
$$
             Q_f\left(\max_i p_i>u\right)\le a_f/u^2 .
$$
因此在零磁化且磁化率发散时，给定次数和任一指定位置以外的信息所产生的数刚性，与把一个额外单位按大盒磁窗加入后很难定位它，可以同时成立。两种试验的测度不同。上述构造还没有证明在更高逆温度下，给单点加荷的记录律与原律有非零重叠。
