# 逐条保留辅助桥的一枚真实端点

**研究推导，待复核。** 用[任意多枚弱起腿](many.md)的有限图、共同非负终窗 $f$ 及 $k$ 枚非负起窗 $y_1,\ldots,y_k$，允许 $k=0$。记原图 $U=V(f,f)>0$，$\lambda$ 为第一倒根，$p_i=f_i V(i,f)/U$。原有 $k$ 条桥的指定共表质量记为 $Q_k>0$。再加 $m\ge1$ 条 $f\to f$ 的普通桥，全部 $k+m$ 条共同扣量。读出这 $m$ 条新桥各自的真实起点 $\mathbf i=(i_1,\ldots,i_m)$，其它资料全部积分。以 $Q_k U^m$ 除所得的测度，记作 $B_m$。与之比较的是初始磁行的独立乘积 $P_m=p^{\otimes m}$。本页未读出同一条新桥的两个端点。

## 结论

$B_m\le P_m$ 逐项成立，二者支撑相同。置
$$
    K=k+m-1,\qquad
    \theta_0=1,\quad\theta_l=\frac{2}{l(l+1)}\quad(l\ge1).
$$
则 $1\le r<2+\theta_K$ 时
$$
    \boxed{\qquad
       \sum_{\mathbf i:P_m(\mathbf i)>0}
                    B_m(\mathbf i)\left(\frac{P_m(\mathbf i)}
                                               {B_m(\mathbf i)}\right)^r
              \le\prod_{l=k}^K
                 \left(1+
                  \frac{C\min\{l,l^{5/2}\lambda/U\}}{2+\theta_l-r}\right).
          \qquad}                                                   \tag{1}
$$
在 $r=2$ 时可取更便于使用的形式
$$
 \boxed{\quad
    \sum_{P_m>0}\frac{(P_m-B_m)^2}{B_m}
       \le C m K\,\lambda/U
                +\exp(Cm K^{9/2}\lambda/U)-1 .
       \quad}                                                       \tag{2}
$$
特别地，当 $m K^{9/2}\lambda/U\to0$ 时，读出这一批真实格点端标的共表试验归一成概率以后，相对于初始磁行的独立抽样在两个方向的二次散度都趋于零。$k$ 固定时只需 $m=o((U/\lambda)^{2/11})$。在初始图 W 的单窗应用中，$\lambda/U$ 还可用该窗相对四点亏损的平方根替换。这里使用当前图的真实根，不能将这项小量预先套到有正额外根的前缀。

## 按端标次序展开

设已指定 $\mathbf i_j=(i_1,\ldots,i_j)$，将前 $j$ 条辅助桥的起窗从 $f$ 换成对应的单点窗。总计 $l=k+j$ 条的这张共表只指定了窗，未条件于任何一步轨迹。用 $Q(\mathbf i_j)$ 记其质量，空表时为 $Q_k$。若质量正，定义
$$
       T_{\mathbf i_j}(x)
            =\frac{f_x Q(\mathbf i_j,x)}{U Q(\mathbf i_j)}
            =\frac{f_x}{U}\,\mathbb E_{\mathbf i_j}V_*(x,f).
$$
最后一步按普通桥拼接，星号在读完这 $l$ 条以后取。由[磁行界 (1)–(3)](many.md#结论)有
$$
 \begin{aligned}
   0\le T_{\mathbf i_j}\le p,\qquad
     &1-\sum_x T_{\mathbf i_j}(x)\le l\lambda/U,\\
   \sum_{p_x>0}T_{\mathbf i_j}(x)
                 (p_x/T_{\mathbf i_j}(x))^r
     &\le 1+\frac{C\min\{l,l^{5/2}\lambda/U\}}{2+\theta_l-r}.
 \end{aligned}
$$
无旧桥时 $T_\varnothing=p$，上式直接取等。特别在 $p$ 的支撑内每一步分母均严格正。由端权的多线性，
$$
               B_m(\mathbf i)=
                  \prod_{j=0}^{m-1} T_{\mathbf i_j}(i_{j+1}) .
$$
此处用的是未补足总质量的核。若每一步单独归一，乘积一般会改变。由最后一个指标开始依次求和即得 (1)，也有 $1-\|B_m\|\le mK\lambda/U$。将 $r=2$ 的乘积按 $1+x\le e^x$ 估计，用
$\sum(P_m-B_m)^2/B_m=\sum P_m^2/B_m-1-(1-\|B_m\|)$
即可得到 (2)。反向则 $\sum(P_m-B_m)^2/P_m\le1-\|B_m\|$。两式在 $\|B_m\|\to1$ 时给出所述概率结论。

例如任意标记函数 $F(\mathbf i)$ 的两份未归一积分之差，绝对值至多为 (2) 右侧的平方根乘 $\|F\|_{L^2(B_m)}$。它允许只在真实共表律中掌握二阶矩，且不需预先截断格点上的大值。
