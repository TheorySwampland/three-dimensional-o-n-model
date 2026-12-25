# 用镜像下的标量高矩恢复给定真面后的混合张量

**研究推导，待复核。** 本页是一个独立的概率不等式。两侧的一般读数可以带符号。先对粗格的一份交叠取有限次指数展开，分出两份单侧函数。得到的核为半正定，因而可读出给定真面以后的混合矩。最后把一个多项式从正实轴上的区间外推到原点。与直接用整个指数函数相比，只须检查常数倍目标阶数以内的矩。

## 条件独立的两侧

给定 $\mathcal P$ 后，随机量 $(U,F,H)$ 与 $(U',F',H')$ 条件独立且同分布。$U,F$ 取值于两个有限维实 Hilbert 空间，$H$ 为实数。记
$$
           R=U\cdot U'+H+H',\quad
           m=\mathbb E[U\mid\mathcal P],\quad Z=U-m .
$$
把第二份对应的 $Z$ 记作 $Z'$。给定某个 $A\ge1$，对足够大的整数 $j$，取偶数 $M$ 在 $2000(A+1)j$ 和 $2000(A+1)j+2$ 之间。设 $0\le f\le j$，$B\ge1$，且
$$
 \begin{aligned}
       &\||U|\|_{16M}\le j^A,\qquad
                     \||F|\|_4\le B j^{A j},\\
       &\|R\|_{8M}\le j^{0.53},\\
       &\left|\mathbb E\left[(F\cdot F') R^b\right]\right|
           \le B^2 j^{0.53(f+b)}\qquad(0\le b\le M).
 \end{aligned}                                                      \tag{1}
$$
$|\cdot|$ 是欧氏长度。最后一行只对整个期望取绝对值。则对 $0\le c\le j$，
$$
       \boxed{\qquad
       \left(\mathbb E\left\|
          \mathbb E[Z^{\otimes c}\otimes F\mid\mathcal P]
                   \right\|_{\rm HS}^{\,2}\right)^{1/2}
                 \le C_A^j B j^{0.28c+0.265f}.
              \qquad}                                             \tag{2}
$$

### 分出单侧函数

置
$$
       C=\mathbb E[R\mid\mathcal P],\quad
       D=\mathbb E[R\mid\mathcal P,U,F,H]-C,\qquad V=Z\cdot Z'.
$$
则
$$
                    R=V+D+D'+C .                                   \tag{3}
$$
这里只用到给定 $\mathcal P$ 后的独立性和标量 $H,H'$ 各自只出现在一边。特别 $D=m\cdot Z+H-\mathbb E[H\mid\mathcal P]$，不必单独控制 $m\cdot Z$。由条件 Jensen，$C,D,D',V$ 的 $8M$ 阶矩范数各不超过 $6j^{0.53}$。

写 $P_M(x)=\sum_{b=0}^M x^b/b!$，取
$$
                       j^{0.44}\le t\le 2j^{0.44}.
$$
由 (1) 末式，
$$
       \big|\mathbb E[(F\cdot F')P_M(tR)]\big|
                        \le B^2 j^{0.53f}\exp(2j^{0.97}).
$$
将 $P_M(tR)$ 换成
$$
                   P_M(tV)P_M(tD)P_M(tD')P_M(tC).                  \tag{4}
$$
两者至 $M$ 次完全相同。对余下总次数 $b$ 的项，用 $\|F\cdot F'\|_2\le B^2j^{2A j}$ 和四个标量的 $2b$ 阶矩范数，误差之和至多
$$
             B^2 j^{2A j}\sum_{b=M+1}^{4M}
                           \frac{(48j^{0.97})^b}{b!}
                                         \le B^2 j^{-10j}.
$$
末步用 $b!\ge (b/\mathrm e)^b$ 和 $M$ 的选择。因而对 (4) 的整份期望仍有上述上界的两倍。

### 只读一个非负项

给定 $\mathcal P$，置
$$
             A_r(t)=\mathbb E[Z^{\otimes r}\otimes F\,P_M(tD)
                                                   \mid\mathcal P] .
$$
将 (4) 乘以 $F\cdot F'$ 再取期望，得到
$$
          \mathbb E\left[P_M(tC)
                      \sum_{r=0}^{M}\frac{t^r}{r!}
                                       \|A_r(t)\|_{\rm HS}^2\right].
$$
$M$ 偶，故 $P_M(x)\ge\min(1,e^x)>0$ 对一切实数成立。只取 $r=c$ 这一项并在 $\mathcal G=\{|C|\le j^{0.55}\}$ 上使用 $P_M(tC)\ge\exp(-2j^{0.99})$，得
$$
       \left(\mathbb E\mathbf1_{\mathcal G}
                                \|A_c(t)\|_{\rm HS}^2\right)^{1/2}
               \le C^j B j^{0.265 f}\sqrt{c!}\,j^{-0.22c}
               \le C^j B j^{0.265 f+0.28c}.
$$

### 回到原点

这是一个 Hilbert 空间值多项式在一整个区间上的界，次数至多 $M$。缩放到 $[1,2]$，取 $1+l/M$，$0\le l\le M$ 作插值节点。第 $l$ 个 Lagrange 基在零点绝对值至多为
$$
                      \frac{(2M)^M}{l!(M-l)!} .
$$
总和至多 $(4\mathrm e)^M$，故上式可传到 $A_c(0)$，只需把 $C$ 换成 $C_A$。最后由 $\|C\|_{8M}\le j^{0.53}$，
$\Pr(\mathcal G^c)\le j^{-0.16M}$。条件 Jensen 及 Hölder 给
$$
     \mathbb E\mathbf1_{\mathcal G^c}\|A_c(0)\|_{\rm HS}^2
        \le \Pr(\mathcal G^c)^{1/4}
                \||Z|\|_{8c}^{2c}\||F|\|_4^2
                       \le B^2 j^{-10j}.
$$
$c=0$ 时中间的 $Z$ 因子取一。合并即得 (2)。

## 再给一份实际历史

设 $\mathcal Y$ 的给出在已知 $\mathcal P$ 后不改变 $(U,F)$ 的条件律，写 $m_0=E_{\mathcal Y}m=E_{\mathcal Y}U$。令
$$
       A_a=\mathbb E[Z^{\otimes a}\otimes F\mid\mathcal P],
                    \qquad Z=U-m.
$$
允许在 $\mathcal P,\mathcal Y$ 上给一个权 $0\le g\le1$，给定两者以后它不再使用前方的样本。以 $E_g$ 表给定 $\mathcal Y$ 并乘 $g$ 的未归一积分。假设在所考察的一份历史上，两份独立后方样本满足
$$
       \left(E_g^{\otimes2}
         |(m-m_0)\cdot(m'-m_0)|^{2b}\right)^{1/(2b)}
                     \le j^{0.53}\qquad (1\le b\le j).
                                                                    \tag{5}
$$
则对 $0\le c\le j$，
$$
 \boxed{\quad
        \| E_g[(U-m_0)^{\otimes c}\otimes F]\|_{\rm HS}
           \le\sum_{a=0}^c\binom ca
               j^{0.265(c-a)}
                           (E_{\mathcal Y}\|A_a\|_{\rm HS}^2)^{1/2}.
     \quad}                                                         \tag{6}
$$
确实先按 $U-m_0=Z+(m-m_0)$ 展开。含 $a$ 个 $Z$ 的项由给定 $\mathcal P$ 的投影写成 $E_g[A_a\otimes(m-m_0)^{\otimes(c-a)}]$ 的重排。取范数的平方，用两份独立后方样本写成 $\langle A_a,A_a'\rangle$ 与交叠的 $c-a$ 次幂的积分。对这两项用 Cauchy 即证。$a=c$ 时直接用 Jensen。
