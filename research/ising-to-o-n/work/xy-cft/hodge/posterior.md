# 翻号过程中的后验协方差

**有限维定理，研究推导待复核。** 取[交错差矩阵](cube.md)及其内积。这里把对应的 Hodge 二次型化为**给定同一份报告**的后验协方差。矩阵的对角项也可并入协方差，剩下一项有与位数无关的界。只用正概率下的有限差分。

## 公式

设 $X$ 任意。给定 $X$ 后，各位 $b_i=\pm1$ 独立，均值 $m_i(X)$ 满足 $|m_i|\le a<1$。对一组 $K$，令 $\mathcal F_K=\sigma(b_i:i\notin K)$。对 $i\notin K$ 记
$$
                  q_i=\frac{b_i}{1+b_i m_i(X)} .
$$
它是给定 $X$ 时将第 $i$ 位的均值向上移动一个无穷小量的对数得分。$w$ 为 $j$ 次表，$j\ge1$，按交错性把指标延到任意顺序，$K$ 总按递增次序列出。记
$$
 \begin{aligned}
   D_j(w)&=\sum_{|K|=j-1}\sum_{i\notin K}E\,[q_i^2 |w_{iK}|^2],\\
   C_j(w)&=\sum_{|K|=j-1}E\operatorname{Var}
             \left(\sum_{i\notin K}q_i w_{iK}\,\middle|\,\mathcal F_K\right).
 \end{aligned}
$$
记 $d^*$ 为真实边缘下的伴随，$\mathcal E_j$ 为普通逐位差分平方和，省去内积中的概率下标。则
$$
 \boxed{\quad
     \|dw\|^2+\|d^*w\|^2=\mathcal E_j(w)+D_j(w)-C_j(w),\qquad
     j\|w\|^2\le D_j(w)\le\frac{j}{1-a^2}\|w\|^2 .
     \quad}                                                        \tag{1}
$$

事实上先给定 $X$，用独立律的伴随 $\delta_X$。由于
$$
 E[q_i f(b)\mid X,b_{\ne i}]=\partial_i f,\qquad
 E[q_i^2\mid X,b_{\ne i}]=\frac1{1-m_i(X)^2},
$$
有 $(\delta_X w)_K=\sum_{i\notin K}q_i w_{iK}$，也有 $D_j$ 的两面界。展开 $E\|\delta_X w\|_{X}^2$，对角项是 $D_j$。其中下标 $X$ 表只对符号取条件内积。对 $i,h\notin K$ 互异，两次用第一式给
$$
          E[q_i q_h w_{iK} w_{hK}]
                      =E[\partial_h w_{iK}\ \partial_i w_{hK}].
$$
这与 $\|dw\|^2$ 中的对应交叉项恰好相反，后者在同一组 $(i,h,K)$ 上有 $\partial_i w_{hK}-\partial_h w_{iK}$。$\|dw\|^2$ 的对角项之和为 $\mathcal E_j(w)$。
最后在不依赖 $X$ 的表上，真实伴随满足 $(d^*w)_K=E[(\delta_X w)_K\mid\mathcal F_K]$，直接对任一低一次表配对即可验证。正交投影损失就是 $C_j$，得到 (1)。实表的结论对复表分别应用于实部和虚部即可。

也可以只从符号边缘读出 (1) 的差 $D_j-C_j$。单个方向 $i$ 的对角项为
$$
          E\frac{|w_{iK}|^2}{1-E[b_i\mid\mathcal F_{K\cup\{i\}}]^2}.
$$
对不同 $i,h$，给定 $K\cup\{i,h\}$ 外诸位，记 $p_{\sigma t}$ 为 $b_i=\sigma,b_h=t$ 的条件概率，$c_{ih}$ 为这两位的条件协方差。则
$$
     \operatorname{Cov}(q_i,q_h\mid\mathcal F_K)
                       =\frac{c_{ih}}{16p_{b_i b_h}^2}.              \tag{2}
$$
确实在实取值 $\sigma,t$ 上，两个单均值分别是 $\sigma p_{\bullet t}/(2p_{\sigma t})$、$t p_{\sigma\bullet}/(2p_{\sigma t})$，乘积的均值是 $\sigma t/(4p_{\sigma t})$。再用 $p_{\sigma t}-p_{\sigma\bullet}p_{\bullet t}=\sigma t c_{ih}/4$ 即得。对角项同样由单均值平方积分得到。

## 只需四次表的后验方差

用[翻号时间](cube.md#只看加噪声时的最小奇异值) $s$，固定 $X$，各均值改成 $e^{-s}m_i(X)$。取真实最低单位奇向量对 $u_s,v_s$，次数分别为三、四。记 $\Lambda(s)=\Lambda_4(p_s)$、$R_{j,s}(w)=D_{j,s}(w)-j\|w\|^2$。由于
$$
       d^*u_s=0,\qquad du_s=\sqrt{\Lambda(s)}\,v_s,\qquad
       d^*v_s=\sqrt{\Lambda(s)}\,u_s,\qquad dv_s=0,
$$
用 (1) 代入[奇值导数 (5)](cube.md#只看加噪声时的最小奇异值)，几乎处处有
$$
   \tfrac12(\log\Lambda(s))'
         =C_{4,s}(v_s)-C_{3,s}(u_s)
                               -R_{4,s}(v_s)+R_{3,s}(u_s).           \tag{3}
$$
后两项在整个时间轴绝对积分至多 $-\frac72\log(1-a^2)$。所以对 $b>0$、$s_*=\log(4n)$ 及 $E_b=\{s\in[0,s_*]:\Lambda(s)<n^{-b}\}$，
$$
   \boxed{\quad
   \left(\log\frac{n^{-b}}{\Lambda(0)}\right)_+
       \le 2\int_{E_b} C_{4,s}(v_s)\,ds-3\log(1-a^2).
   \quad}                                                          \tag{4}
$$
取任一可测的最低单位对即可，例如在各最低特征空间上依次投影标准基，归一第一枚非零投影。更精确地，(4) 左侧等于 $2\int_{E_b}(C_{4,s}-C_{3,s})\,ds$ 加上绝对值至多 $-7\log(1-a^2)$ 的误差。

在[每格一位的磁报告 (1)](bit.md#实际符号表)中从振幅一出发，初始偏置上界可取 $a=1/2$。于是在 W、H、单盒 (P) 下，如果非共形，则对每个固定 $b>0$，
$$
            \lim_{L\to\infty}
                  \frac1{\log L}\int_{E_b} C_{4,s}(v_s)\,ds
                             =+\infty.                              \tag{5}
$$
同一发散在原格先取 $r\to\infty$ 的下极限后也成立。这里只须把 (4) 用在各个有限表上，再用[负幂上界 (2)](bit.md#实际符号表)，不用交换奇向量与极限。每一项 $C_{4,s}$ 只对**少看三位**的真实后验作比较。但方向由其余报告选定，普通固定方向的平均预测误差尚不足以给 (5) 所需的反向界。
