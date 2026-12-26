# 二荷的负部控制任意弱磁窗内的开路

**研究推导，待复核。** 对 $\beta_\chi$ 的三维最近邻自由 XY 假设[非零全格距磁极限](../normalization.md)。记 $a_s,b_s$ 如[原半径二荷](calibrate.md)，写
$$
   Y_s^{(2)}=\sum_{|x|_\infty\le s}
                 \langle z_0^2\bar z_x^2\rangle_\infty,\qquad
   \sigma_s=\sqrt{Y_s^{(2)}/s^3}.
$$
当 $D_2<3/2$ 时 $\sigma_s\asymp b_s$，而端点 $D_2=3/2$ 以下先保留 $\sigma_s$。允许任意有限铁磁子图、逐边削弱，第一轴场 $h\ge0$ 可在窗内外任意分布。写
$$
     G=K_0,\qquad K_h(i,j)=\langle Y_iY_j\rangle_h,\qquad
     m_i=\langle X_i\rangle_h,\qquad U_i=\langle\cos(2\theta_i)\rangle_h .
$$
$Q$ 是边长 $s$ 的体窗，$f$ 是其均匀概率。$g$ 是支在任一相同边长窗的非负权，逐点至多 $C_0/s^3$。以 $U_f,m_g$ 表加权值。则
$$
  \boxed{\quad
     \int D_Q\,d\mu_{hg,h}
             \le C s^3 (a_s+m_g)(U_f+\sigma_s),
        \qquad D_Q=\sum_{i\in Q} T_i .
  \quad}                                                            \tag{1}
$$
这里读[真实单色开路](vacuum.md#记号与抽路)的绝对时间，不先按端点质量归一。若 $K_h(i,f)\ge c a_s^2$ 于 $Q$，且 $m_*=\max_Q m_i\le\epsilon a_s$，$\epsilon$ 充分小，则
$$
  \boxed{\quad
        U_f\le C (m_*/a_s)\sigma_s .
  \quad}                                                            \tag{2}
$$
尤其在二荷可积时，(1) 的弱窗单位为 $a_s\Gamma_s$，$\Gamma_s=s^3 b_s$，没有格距的对数损失。相对[任意图的实际步数估计](../amplitude/natural.md#一枚弱窗)，这里不保留第二枚很小的真实磁化。

## 一次与二次磁插入

写随机量 $A=\sum_i f_i\cos(2\theta_i)$，$B=X_g$，并令 $I=s^{-3}\int D_Q\,d\mu_{hg,h}$。有
$$
 \begin{aligned}
              I &\le \langle A B\rangle_h,\\
     \langle A B^2\rangle_h
        &\le U_f [G(g,g)+m_g^2]
             +\int \sum_i f_i T_i\,d\mu_{gg,h}+2m_g I .             \tag{3}
 \end{aligned}
$$
确实按第一色实腿展开。单插入 $B$ 的腿必配到一枚实际场腿，所有被选段的收缩系数为一，路径权正是 $\mu_{gh,h}$。对 $\cos(2\theta_i)$ 用矩阵 $\operatorname{diag}(1,-1)$ 的两枚腿。若放在这一条路上，其条件贡献为 $T_i$。具体地，原点 $i$ 共有 $n$ 对，路经过 $j$ 对，切开一对并将两枚新腿分给两端，费用合计为 $j/(n+1)$。若不放在指定路上，则在余图上读二荷并乘余下平方振幅，非负且至多 $U_i$。这也由[时间切口](pairing.md#一枚访问点)的同一计数直接得到。

对两枚 $B$ 腿，若实际互配，则质量为 $K_h(g,g)\le G(g,g)$，标记在路上给 (3) 的单积分。若分别连到场腿，先抽有标记的那一条，其余端点的磁化在余图上至多为 $m_g$，给最后一项。标记落在两条路外时用总质量至多 $m_g^2$。标记只需放在一处，闭圈的矩阵迹为零。以上考虑单次插入时，$T_i$ 的条件均值便已足够。

逐路撤场并用[普通桥的一阶上占据](../amplitude/occupation.md#允许重访)，有
$$
       \int\sum_i f_i T_i\,d\mu_{gg,h}
                         \le C b_s a_s^2 .
$$
这里时间至多为窗内起步数加一，全格 $G_\infty(g,g)\le C a_s^2$。还可按实际配偶依次剥去四枚 $B$ 腿，一对直接相配付 $G(g,g)$，单独接场付 $m_g$，故
$$
                 \langle B^4\rangle_h\le C (a_s+m_g)^4.             \tag{4}
$$

## 只向负侧比较真空

置 $A_-=\max(-A,0)$。有
$$
            \langle A_-^2\rangle_h
              \le\langle A_-^2\rangle_0
              \le\langle A^2\rangle_0\le C\sigma_s^2 .
$$
事实上给定 $d_i=X_i^2$，两色符号分别为铁磁 Ising。相对零场，第一色的场增压随每个 $d_i$ 不减，由 Griffiths 对所增加的场及随 $d_i$ 增大的边作用分别比较。由[零场振幅格条件](../amplitude/patch.md#两个振幅向量)和 $A=\sum f_i(2d_i-1)$ 得第一步。最后一步将零场的二荷二点用 Ginibre 补到全格。于是 $\langle |A|\rangle_h\le U_f+C\sigma_s$。

令 $M=a_s+m_g$。由 (3)、(4) 及 Cauchy，
$$
  \begin{aligned}
     I^2&\le\langle |A|\rangle_h\langle |A| B^2\rangle_h\\
         &\le C (U_f+\sigma_s)
            \left[(U_f+\sigma_s)M^2+M I\right] .
  \end{aligned}
$$
这里 $|A|=A+2A_-$，并用了 $b_s\lesssim\sigma_s$。解二次不等式即得 (1)。

最后取 $g=f$，单点用[换腿 (1)](transfer.md#有限图的换腿)，得 $K_h(i,f) U_i\le 2m_i B_i(f,h)$，其中 $2B_i(f,h)=\int T_i\,d\mu_{fh,h}$。求平均即
$$
      c a_s^2 U_f\le m_* I\le C m_* a_s(U_f+\sigma_s).
$$
取 $\epsilon$ 充分小，吸收得到 (2)。若 $Q$ 的固定大倍率邻域完整，且 $m_*/a_s$ 足够小，则所需的行下界由[真实外端比较](transfer.md#真实外端)取得。
