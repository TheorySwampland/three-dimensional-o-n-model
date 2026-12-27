# 任意磁秩的约化驻定理想由收敛级数生成

**研究推导，待复核。** 采用[满秩参数族](wedge.md)的条件。记
$$
    S=\mathbb C\{x_1,\ldots,x_r\},\quad R=\mathbb C[[x_1,\ldots,x_r]],\qquad
          I=\sqrt{(F)R},\quad J=I\cap S .
$$
取复根式。实系数的 $F$ 所得的 $I,J$ 均保持共轭，收敛生成元可取实系数。这与只看实解所得的消失理想不必相同。

## 结论

有
$$
                \boxed{\qquad I=J R .\qquad}                       \tag{1}
$$
特别地存在有限个收敛实级数 $g=(g_1,\ldots,g_p)$ 使
$$
                    (g)^m\subset (F)\subset(g)
                    \quad\text{在形式环内}                         \tag{2}
$$
对某个固定正整数 $m$ 成立，$g$ 生成 $J$。故任一实或复形式弧 $a$ 满足
$$
             F(a)=0\quad\Longleftrightarrow\quad g(a)=0 .
$$
用 $\operatorname{ord}$ 表所有分量的最小消失阶，则
$$
       \operatorname{ord}g(a)
               \le\operatorname{ord}F(a)\le m\operatorname{ord}g(a).
                                                                    \tag{3}
$$
此外，若 $\widehat h\in R$ 在[每个分支的参数族 (1)](wedge.md#结论)上代入后都收敛，就有 $h\in S$ 使
$$
                         \widehat h-h\in I.                         \tag{4}
$$
并不要求 $\widehat h$ 在所有参数方向上先有收敛半径。

## 逐分支的核与强单射

取 $I=\bigcap_i \mathfrak p_i$，$J_i=S\cap\mathfrak p_i$。对每一项取[满秩收敛映射](wedge.md)，得解析局部环同态
$$
               \varphi_i:S\longrightarrow\mathbb C\{t,v\} .
$$
其一般秩和形式秩均为 $\dim R/\mathfrak p_i$，完成后的核为 $\mathfrak p_i$。由 [Gabrielov 秩定理，Belotto da Silva、Curmi、Rond 定理 1.2](https://arxiv.org/pdf/2008.13130#page=3)，解析秩也为同一个数。于是由[命题 2.1(3)](https://arxiv.org/pdf/2008.13130#page=11)，
$$
                   \mathfrak p_i=(\ker\varphi_i)R=J_i R .
$$
此处核交换完成用到目标解析环是整环。并且由[强单射定理 1.6](https://arxiv.org/pdf/2008.13130#page=5)，若 $\widehat\varphi_i(\widehat h)$ 收敛，就有 $h_i\in S$ 与 $\widehat h$ 的形式拉回完全相同。故 $\widehat h-h_i\in\mathfrak p_i$。强单射在这里指拉回后收敛的形式像已有解析原像，允许映射有核。

## 分支的拼接

完成在有限生成 $S$ 模上正合，故 $I=(\bigcap_i J_i)R=J R$。还可取
$$
        C=\operatorname{coker}\left(S/J\longrightarrow
                                         \bigoplus_i S/J_i\right) .
$$
$(h_i\bmod J_i)_i$ 在 $C$ 中的像完成后为零，因为这时有 $\widehat h$ 的共同原像。有限模到其完成单射，故原像已经存在于 $S/J$，得 (4)。同样可将实形式读数的解析原像按共轭平均。

最后选 $J$ 的有限组生成元，加共轭后取实部和虚部。每个 $g_i$ 的某个正整数次幂在 $(F)$ 内。将这些次数之和取为 $m$ 即得 (2)。在实形式环内对系数平均即可。若 $J=0$ 取 $m=1$。将 (2) 代入一元弧，直接得到 (3)。

## 对真实柱的直接上盖

设 $P$ 无非磁三次正底。对[同点真实步 (3)](../taylor/chart.md#时间尾占优时不丢掉步)取柱增量 $\xi_i$、步 $u_i$ 和时间尾 $s_i$。由 (2) 对每个固定 $N$ 有
$$
 \begin{split}
       |g(\xi_i)|^m
           &\le C_{P,N}
                      \big(|u_i|+|\xi_i|^{N}+s_i^{N/2}\big),\\
       |u_i|&\le C_{P,N}
                      \big(|g(\xi_i)|+|\xi_i|^N+s_i^{N/2}\big).
 \end{split}                                                        \tag{5}
$$
只须将两份形式理想包含的表示分别截断到 $N$ 次，在实参数处求值时忽略更高次项。对[同片不动律](../extended/fixed.md)即使有非磁三次正底，第一式也对 $\xi=x(Q)-x(P)$ 成立，$u,s$ 均置零。这里仍有任意固定阶的 $|\xi|^N$ 余项。尚未把它换成 $|u_i|$ 的超一次幂，也没有由 $g$ 生成根式推出原生成向量 $F$ 收敛。
