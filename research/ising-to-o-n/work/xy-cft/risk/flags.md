# 两端真角的互信息和半周商

**格点推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。允许任意有限原格子图及删弱边。设
$$
       U\subset Q_s,\qquad V\subset Q_R^c,\qquad
       \rho=s/R\le1/32,\qquad s\ge1 .
$$
令 $h=1$ 表示读两端所有真角，$h=2$ 表示在至少一个端只读整张角表在**整体反号**下的轨道。以 $P_h$ 表所读的联合律，$q_h$ 表这两个真实边缘的乘积，$p_h=dP_h/dq_h$。取[小接线严格幂](../smoothing/pin.md)的 $\gamma>1/2$。则
$$
 \boxed{\begin{aligned}
      D(P_1\Vert q_1)&\le C\rho^{2\gamma},\\
      D(P_2\Vert q_2)&\le C\rho^{4\gamma}(1+\log(1/\rho))^2,\\
      \|p_h-1\|_{L^a(q_h)}&\le C_a\rho^{h\gamma},
                         &&1\le a<\frac{12}{8+h}.
 \end{aligned}}                                                      \tag{1}
$$
特别是半周商的互信息有严格超过二的距离幂。两边各作私人随机通道仍可用上述三个界，不要求通道有有限字母数。半周商只在一端取即可，因为另一端整张表的公共号在给定其轨道和对侧半周商后仍公平。

## 各端选择可恢复真角的最小区域

记 $n=\lfloor\log_2(R/s)\rfloor$。按真实角抽取两色的 FK 开闭，按同一组开闭看逐级扩大的两端
$$
     A_i=Q_{2^i s},\qquad B_j=Q_{2^{n-j}s-1}^c,
                  \qquad 1\le i,j\le n .
$$
各自只用端内开边分簇。碰到所读集合又碰到端区朝向间隙的边沿的簇称为活跃。对同一端，两色中有一色的活跃簇数不超过一时称为成功。取各端第一次成功的编号 $I,J$，全失败则取 $n+1$。在 $P_h$ 的扩充中，两端用同一个全图样本。在 $q_h$ 的扩充中各用一个独立的全图样本。未做半周商前先抽开边及编号，编号不依赖每个端的共同反号。下文省去下标 $h$ 和扩充记号。

由[两色截断穿越 (1)](bands.md)，有
$$
 \begin{aligned}
      P(I>i),\ q(I>i)&\le C2^{-4\gamma i},\\
      P(J>j),\ q(J>j)&\le C2^{-4\gamma j},\\
      P(I>i,J>j),\ q(I>i,J>j)&\le C2^{-4\gamma(i+j)}
                  \qquad(i,j\ge0,\ i+j<n).
 \end{aligned}                                                       \tag{2}
$$
的确，失败使本端的两个颜色在相应环带各有至少两条不同穿越簇。两带不交时，可以先给定一带外的振幅和开闭，故第三行对共同样本也成立。编号为零或太小时用平凡界。取 $m=n-4$，称 $i+j\le m$ 为好项。由 (2)
$$
         P(I+J>m)+q(I+J>m)\le C n 2^{-4\gamma n}.                   \tag{3}
$$
这里用 $i+j=m-1$ 诸 $(i,j)$ 的 $I>i,J>j$ 事件取并，故不需要比较相互重叠的两份记录。

好项上，记两份原记录连同该项事件的未归一律为 $P_{ij},q_{ij}$。则
$$
    \boxed{\quad
       \left|\log\frac{dP_{ij}}{dq_{ij}}\right|
                    \le C\,2^{-h\gamma(n-i-j)} .
        \quad}                                                       \tag{4}
$$
为说明这一点，按当前成功颜色分项，两色都成功时用事前约定的次序。每端把成功的颜色作为横色，另一色作为第一色。读第一色全部有号坐标、两色的全部内边开闭，若横色有一枚活跃簇，再读该簇真号。较早编号的失败可由本端现有的开闭确定。其余碰到所读集合的横色簇不接间隙，无论两端是否共同抽样，都可由本端独立公平号补回。这些操作恢复所需全部真角。

对这两份记录，可用[任意两轴的密度 (1)](orthogonal.md)。横色指定负号时，将该端的轴一起旋转 $\pi$ 即可。取半周商时改用[指定横色号后的偶密度 (1)](halfturn.md)，补回未读簇号的独立核与反号作用相容。两端曲率至多 $C2^{-\gamma(n-i-j)}$。所有限制均按各自记录独立施加，故未归一律也适用。最后忘掉辅助记录并合并选择颜色的各项，即得 (4)。

## 在原记录上收回余项

以 $P_*,q_*$ 表好项的和，写
$$
           f=dP_*/dq,\quad u=dq_*/dq,\quad b=d(P-P_*)/dq,\quad
           p=f+b.
$$
此处密度都在忘掉编号后的原记录上。由 (3)，$0\le u\le1$ 及
$\int(1-u+b)\,dq\le C n 2^{-4\gamma n}$。而[真实边缘下的可积性 (2)](../../ising-ii/compact.md#真实边缘下的可积性)给 $\int p^{3/2}dq\le C$。具体可在 $Q_{4s}$ 切开图，用[自由子图乘积支配](../../ising-ii/annulus/twist.md)先比较两个自由边缘积。内外两对端的扭转都由固定比例的柱曲率界控制，删弱边不妨碍使用上界。

令 $\Phi(x)=x\log x-x+1$。由凸性、(4) 及边缘乘积在各项中的质量，
$$
 \begin{aligned}
    \int u\Phi(f/u)\,dq
       &\le \sum_{i+j\le m}\int\Phi(dP_{ij}/dq_{ij})\,dq_{ij}\\
       &\le C\sum_{i+j\le m}
               2^{-4\gamma(i+j)}2^{-2h\gamma(n-i-j)}\\
       &\le
          \begin{cases}
                C2^{-2\gamma n}, &h=1,\\
                C n^2 2^{-4\gamma n},&h=2.
          \end{cases}
 \end{aligned}                                                       \tag{5}
$$
$u=0$ 时 $f=0$，第一行的被积式取零。又
$$
       \Phi(p)\le \Phi(f)+b\log^+p
          \le u\Phi(f/u)+1-u+b\log^+p.
$$
若 $B=\int b\,dq>0$，由 $b\le p$ 和 Jensen，
$$
       \int b\log^+p\,dq
               \le 2B\log\frac{\int b(1+\sqrt p)\,dq}{B}
               \le 2B\log(C/B)\le C n^2 2^{-4\gamma n}.
$$
这便从 (5) 得到 (1) 的互信息。并未把包含两份编号的完整扩充律代入互信息。

对 $1\le a<12/(8+h)$，用同样的凸性估计有
$$
   \int|f-u|^a dq
       \le C_a\sum_{i+j\le m}
               2^{-4\gamma(i+j)}2^{-ah\gamma(n-i-j)}
       \le C_a 2^{-ah\gamma n}.
$$
插值给
$\|b+1-u\|_a\le C(n2^{-4\gamma n})^{3/a-2}$，由 $4(3/a-2)>h$ 足够。有限表近似或有限分割上的凸积分上确界把结论传到自由极限。

## 不同精度下的超额质量

同一分解还给出以下双向比较。对 $\rho^{h\gamma}\le v\le1$，
$$
    \int(dP-e^{Cv}dq)_+ + \int(dq-e^{Cv}dP)_+
        \le C\left(1+\log\frac{v}{\rho^{h\gamma}}\right)
                      \left(\frac{\rho^{h\gamma}}{v}\right)^{4/h}.
                                                                    \tag{6}
$$
确实将好项截在 $i+j\le k$，其中 $k$ 取
$\min(m,\lfloor\log_2(v/\rho^{h\gamma})/(h\gamma)\rfloor)$。
其余质量至多 $C(1+k)2^{-4\gamma k}$，所保留的每一项都有 (4)。这没有给出小于固定常数以后反向密度的可积性。
