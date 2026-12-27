# 略低矩的全部盒保留原权和严格超一次幂

**研究推导，待复核。** 取[驻定一端的整盒割线](pivot.md)及同一份实际轴。在所需窗口内只用 $K_*p=p,\ K_*q_j=q_{j+1}$ 和相邻两档的完整带分隔。$d_{\rho,a}(j)\le d e^{\lambda|j|}$，$1<\rho<\infty,\ a\ge4$，$L=\log(e/d)$。记 $\mu_{j,n}=(p_{B_n}+q_{j,B_n})/2$，$g_{j,n}=(q_{j,B_n}-p_{B_n})/(q_{j,B_n}+p_{B_n})$，**未除以 $d$**。$\Delta x=(q_0-p)\mathbf F$。

## 结论

任取 $1\le s<\rho$ 和
$$
 \boxed{\qquad
       1<\tau<1+(\min(2,\rho)-1)\frac{\rho-s}{s(\rho-1)} .
        \qquad}                                                     \tag{1}
$$
则存在足够大的固定窗口倍数及足够小的固定折扣上限，使在同一实参数邻域内
$$
     \boxed{\qquad
        \|g_{0,n}\|_{s,\mu_{0,n}}
                       \le C (1+n)^3\big(|\Delta x|+d^\tau\big)
                              \qquad(n\ge1).
            \qquad}                                                 \tag{2}
$$
特别 $d_{s,a}(0)\le C(|\Delta x|+d^\tau)$，也可把输出权取为三。$1<\rho\le2$ 时上限恰为 $\rho/s$。任意固定 $C_f>0$ 和 $\eta>0$，在 $|j|\le C_f L$ 上同样有
$$
     \|g_{j,n}\|_{s,\mu_{j,n}}
                \le C(1+n)^3 \big(e^{\eta|j|}|\Delta x|+d^\tau\big).
                                                                    \tag{3}
$$
取更大的固定窗口倍数后使用。若 $s=1$，先稍增大 $s$ 使 (1) 仍成立即可。下一节令 $s>1$。

## 不在局部盒逐原子比较

设 $\theta=(\rho-s)/(s(\rho-1))$。选 $\gamma<\min(2,\rho)$ 使 $\gamma>1$ 且 $1+(\gamma-1)\theta>\tau$。在 (2)–(3) 所需时刻以后再留 $C_4 L$ 步，$C_4$ 先固定到足以把半宽 $d^{-1}$ 的盒缩到常数。用[整盒展开 (2)](pivot.md#距离和结论)，令
$$
         w=(J_t^x)^{-1}\Delta x,\quad
         Z_{j,n}=Z_{t,B_t^j w,n},\quad
         Y_{j,n}=\frac{p_{B_n}}{p_{B_n}+q_{j,B_n}}\,Z_{j,n}.
$$
因分子系数至多一，按[任意预定阶的密度 (1)](transit.md#柱上的响应)及总变差余量，
$$
 \begin{aligned}
        \|Y_{j,n}\|_{\rho,\mu_{j,n}}
                        &\le C(1+n)^3 e^{\epsilon |j|}|\Delta x|,\\
        \|g_{j,n}-Y_{j,n}\|_{1,\mu_{j,n}}
                        &\le C(1+n)^C d^\gamma,\\
        \|g_{j,n}-Y_{j,n}\|_{\rho,\mu_{j,n}}
                        &\le C(1+n)^a d e^{(\lambda+\epsilon)|j|} .
 \end{aligned}                                                       \tag{4}
$$
$\epsilon>0$ 可任意小。首行让响应只在 $p$ 自身的高矩计费。固定任意 $C_5$，$n\le C_5 L$ 时在后两行之间插值即可得
$$
       \|g_{j,n}\|_{s,\mu_{j,n}}\le
          C(1+n)^3e^{\epsilon|j|}|\Delta x|+C_{C_5} d^\tau .         \tag{5}
$$
确实先把 $\lambda,\epsilon$ 选小到在 $(C_f+C_4)L$ 步内仍有严格指数余量，再吸收 $L$ 的固定次幂。$\epsilon$ 还可令小于 $\eta$。此处若直接在任意大盒上使用 (4)，会遇到第二行多项式次数大于三的问题。

## 按完整网格盒补读

令 $h=\lceil K_0 L\rceil$，$K_0$ 充分大。对 $h\le n\le d^{-1}$，用[逐档保留完整环](../equator/sparse.md#每一档都保留完整报告环)的路径，从粗位到细位每次补一只网格盒的一整个档。最粗时刻 $j+l$，$l=\max(1,\lceil\log_b(1+n/h)\rceil)$。最上面只读半宽 $C_b h$ 的一座盒。在相对第 $i$ 步，$0\le i<l$，至多有 $C \max(1,n/(b^i h))^3$ 次补读。末记录含 $B_n$ 所求全部字母。

对混合律的选择标签取随已知历史的后验均值。以 $D_\alpha$ 表一次补读的鞅差；顶部用初始得分本身。对 $1<s<\infty$ 都有
$$
                  E_\mu |D_\alpha|^s\le C_s
                        \big(\|g_{j+i,C_b h}\|_s^s+e^{-c h}\big) .
                                                                    \tag{6}
$$
用[一整批的条件式 (3)–(4)](../equator/sparse.md#一批无正底限制的补读)即可。该处在把各次费用直接相加时要求指数至多二；单次式对大于二仍有效。确切地说，$A,B$ 为两份当前后验权，$a_y,b_y$ 为新增整批条件概率，则在 $A+B=1$ 下
$$
           (2AB)^s\sum_y\frac{|a_y-b_y|^s}{(Aa_y+Bb_y)^{s-1}}
                  \le 2^s\min(A,B)
                            \sum_y\frac{|a_y-b_y|^s}{(a_y+b_y)^{s-1}} .
$$
后一和式逐项对两个变量的偏导在非负象限除原点外有共同上盖。换成局部条件核的误差因 $\min(A,B)$ 得以用两份各自的条件分隔。对局部项给定近处历史，$\min(A,B)$ 的条件期望受两局部权的较小者上盖。再用两份概率的 $s$ 次根差作三角估计，见所引式，即得 (6)。此证明不需要给出本次新增整批的最小概率。已给的更粗层资料可先补齐当前层远处的报告，再经共同处理，见[在每条路径保留顶部](../equator/excision.md#每条路径留下同一个粗盒)。

令 $v=\min(2,s)$。对 $s\le2$ 用 $|x+y|^s$ 在 $x$ 处的一阶余项至多 $C_s |y|^s$。对 $s>2$ 用余项至多 $C_s(|x|^{s-2}y^2+|y|^s)$，对全部部分和的最大 $L^s$ 范数使用 Hölder 并吸收。鞅差使一次项均值为零。故末端再投回目标盒后有
$$
             \|g_{j,n}\|_s\le C_s
                        \left(\sum_\alpha\|D_\alpha\|_s^v\right)^{1/v}.
$$
以 $C_5$ 足够大在 (5) 中覆盖所有 $C_b h$，取 $K_0$ 使 $e^{-ch/s}\le d^\tau$。令 $\epsilon<3\log b/v$，按 $i$ 计几何级数，得到
$$
      \|g_{j,n}\|_s
             \le C(n/h)^{3/v}
                       \left(h^3 e^{\epsilon |j|}|\Delta x|+d^\tau\right).
                                                                    \tag{7}
$$
$3/v\le3$，故 (5) 与 (7) 给出 (2)–(3)。$n>d^{-1}$ 用 $|g|\le1$ 及 $\tau<2$ 即可。不必把 $h^3$ 作为附加的距离系数。

## 所有增长尺度的体积幂

更有
$$
               \|g_{j,n}/d\|_{s,\mu_{j,n}}
                            \le n^{3/\min(2,\rho)+o(1)}
                                                                    \tag{8}
$$
于 $n\to\infty,\ n\le d^{-1}$ 及固定 $j$，这里 $\lambda\to0$。为得 $s<2\le\rho$ 时的二阶体积幂，可在 (6) 直接用输入阶 $\rho$，得到
$$
          \|g_{j,n}/d\|_{\rho,\mu_{j,n}}
                \le C(n/h)^{3/\min(2,\rho)} h^a e^{\lambda |j|}
                       \qquad(h\le n\le d^{-1}).
$$
此式按 $\log n\gg\log L$ 即够。若 $\log n=O(\log L)$，不能直接付这个 $h^a$。下页用[响应的局部增量](circle.md)补齐任意慢的增长，不要求更长时间窗口。
