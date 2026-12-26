# 在真实终时选择阶数，或取得一根带内方向的高阶响应

**研究推导，待复核。** [虚拟剂量](dose.md)在五阶用到了不定号交叉项的精确抵消。任意固定阶仍可作同一份真首达试验，代价是还有一种结论，带内某个方向自身的累积量很大。这里保留选择该方向所用的数组，且原来只从外部读入的磁腿在每份给定报告上仍为线性。

## 加权张量

采用[五阶检验](dose.md#一般的逐次试验)的全部设定，沿用真实时刻 $s$、每处预算 $t$、虚拟剂量 $v_i$、对角阵 $V$、$A=td$ 和线性外腿 $U_s=U+b_s q$。初值按[任意厚度](startup.md)取 $b_0=\beta$。固定时刻和虚拟表，记
$$
             X=V^{1/2}q,\qquad
       T_k=\operatorname{cum}_s(U_s,\underbrace{X,\ldots,X}_k),
       \qquad
       B_l=\operatorname{cum}_s(\underbrace{X,\ldots,X}_l).
$$
这里 $l$ 是阶数，$B_l$ 与真首达位置 $i$ 的占时超鞅无关，以下将后者另记作 $M_i$。除特别说明外，所有范数都是有序位置与颜色的平方和开根。$T_k$ 可以有一列或多列输出。对 $k\ge2,\ 2\le l\le k$，记
$$
  \begin{aligned}
      R_{kl}(a,i_1,\ldots,i_k)
          &=\sum_x T_{k+2-l}(a,x,i_l,\ldots,i_k)
                                         B_l(x,i_1,\ldots,i_{l-1}),\\
         R_{k2}(a,i_1,\ldots,i_k)
          &=\sum_x T_k(a,x,i_2,\ldots,i_k)B_2(x,i_1).
  \end{aligned}
$$
$x$ 和 $i_j$ 在此都包括位置和颜色，$a$ 是输出。第二行仅说明 $l=2$ 的情形。于是 $\langle T_k,R_{k2}\rangle\ge0$，而 $l\ge3$ 时
$$
            \|R_{kl}\|\le\|B_l\|_{1\to l-1}\|T_{k+2-l}\|
$$
只用 $B_l$ 从一枚实列到其余有序指标的算子范数。

## 结论

固定任意整数 $n\ge3$，$\delta>0$ 充分小。存在固定 $a,c>0$，只依赖该阶、窗和模型。以下对某次初始检验，或者同一次报告的终时检验，保留 $V$ 及所有位置。令
$$
       \sigma=a A,\qquad
       Q_n(v)=\sum_{k=1}^n\frac{\sigma^{1-k}}{k!}\|T_k\|^2
                         +\frac{1}{2\sigma^2}
                               \operatorname{tr}(B_2 T_2^2).
                                                                    \tag{1}
$$
末项对输出求和。充分大 $R$ 有以下选择。

* 初图在某个奇数 $3\le k\le n$ 满足
    $$
       \|\operatorname{cum}_0(U+\beta q,q,\ldots,q)\|^2
                                  \ge c\delta\, d^k/A ,              \tag{2}
    $$
    其中有 $k$ 份 $q$。
* 或者能作[逐次扣减的真实报告](dose.md#一般的逐次试验)，以统一正概率得到同一终时的[首达位置与系数 (2)–(3)](dose.md#终时条件)，还同时有
    $$
      \boxed{\quad Q_n(v)\le C_*\delta,\qquad
                   \sum_i v_i M_i\ge c A .\quad}                   \tag{3}
    $$
    若用 $h=A$ 的虚拟减量门槛，则同一份真实终时桥 $\nu$ 还满足
    $$
        \int\sum_{j=-d}^d(1-v_{I_j^\gamma}/t)d\nu
                                          \le C_*d/A .
    $$
    在这份状态上，至少出现下列一项。
    $$
      \boxed{\begin{aligned}
         &\|T_{n+1}\|^2\ge c\delta A^n,\qquad\text{或}\\
         &-\langle T_k,R_{kl}\rangle\ge c\delta A^k
                            \qquad(4\le k\le n,\ 3\le l\le k).
      \end{aligned}}                                                \tag{4}
    $$
    第二项只需一对阶数出现。$n=3$ 时只有第一项。

因此令 $Y=\sqrt{V/t}\,q$，即每处只乘 $[0,1]$ 内的标量。终时若第一项成立，则 $\|\operatorname{cum}_\tau(U_\tau,Y,\ldots,Y)\|^2\ge c\delta d^{n+1}/A$。若第二项成立，则
$$
       \|\operatorname{cum}_\tau(\underbrace{Y,\ldots,Y}_l)
                                          \|_{1\to l-1}\ge c d^{l/2}.
                                                                    \tag{5}
$$
这里没有 $A$ 的损失。直接用 (3) 得 $\|T_k\|\le C_n\sqrt{\delta}\,A^{(k-1)/2}$，对 (4) 的两份外腿张量作 Cauchy 即得。

## 耗散的计算

初态反号对称去掉偶数 $k$ 的 $T_k$，同时去掉末项，$T_1$ 的平方趋零由[起始回归 (1)](startup.md#初始回归)得。若 $Q_n$ 初值大于 $\delta$，代入 $V=tI$ 得 (2)。否则 $Q_n$ 为非负齐次项之和，次数至少一，可作[虚拟剂量](dose.md)的试验并得到 (3)。其中 $C_*$ 可取与 $a$ 无关，因为该文 (4) 的代价只用初值及报告门槛；网格精度可以依赖 $a$。

在终时用同一状态处的漂移 $\sum_i v_i F_i$，$F_i$ 为所引文对 (1) 的逐点漂移。仍先冻结 $V$，只按真实报告率 $v_i$ 及真实反馈求导，记为 $\mathcal D$。对 $k\ge2$，
$$
    \mathcal D\|T_k\|^2
          =\|T_{k+1}\|^2-
                2\sum_{l=2}^k {k\choose l-1}\langle T_k,R_{kl}\rangle .
                                                                    \tag{6}
$$
事实上对带外腿一次、$X$ 变量 $k$ 次求后验对数矩母函数的混合导数，创新项多一枚 $X$，漂移把这些标签分到两个非空组、再用一个共同的 $X$ 指标相接，见[三阶漂移](filter.md#三阶漂移中的抵消)。不含外腿的一组取 $l-1$ 个输入标签。若取全部 $k$ 个，则与外腿微分精确抵消。其余各式与 $T_k$ 的内积在所有标签重排下相同，故得 (6)。$k=1$ 时只有创新项的平方。

对 $k=3$ 改用[五阶耗散 (1)](../schur/fifth.md#常速报告)，即
$$
       \mathcal D\big(\|T_3\|^2+3\operatorname{tr}(B_2 T_2^2)\big)
                 \le\|T_4\|^2 .
$$
其中两项按相同系数 $1/(6\sigma^2)$ 入 (1)。再加上 $v_i'=-v_i$ 造成的各齐次项的负漂移，以及前两项原窗预测和反馈协方差的漂移率 $\|T_1\|^2$。后者恰被 $k=1$ 的显式负漂移抵消。

对 $k\ge4$ 舍去 (6) 的 $l=2$ 项。于是有
$$
 \begin{aligned}
     c_0\delta A
       &\le \sum_i v_iF_i\\
       &\le n\sigma Q_n+
              \frac{\sigma^{1-n}}{n!}\|T_{n+1}\|^2+
         2\sum_{k=4}^n\frac{\sigma^{1-k}}{k!}
                  \sum_{l=3}^k {k\choose l-1}
                                  (-\langle T_k,R_{kl}\rangle)_+ .
 \end{aligned}
$$
首项上界来自 $k=1,\ldots,n-1$ 的创新项平方，每个相对于 (1) 中的相应项只多 $(k+1)\sigma$。取 $a<c_0/(2n C_*)$，由 (3) 可吸收该项，余项之一必达相应量级，即得 (4)。

## 删除稀疏表

对任意固定的输入枚数 $l$，取 $x'>\max(x,1)$。由[任意外腿的条件上界 (3)](sparse.md#任意外腿的后验上界)，在同一终时可对 $\operatorname{Var}_\tau(F)\le C$ 的任意外腿同时使用
$$
     \sup_{\max_i n_i\le\Delta_R}
       \sum_{\xi\in\mathcal E}
               |\operatorname{cum}_\tau(F,Y_{\xi_1},\ldots,Y_{\xi_l})|^2
                     =O_{\mathbb P}(\Delta_R\,d R^{(1+x')/2}).
$$
这里 $n_i$ 为该文的位置使用数。故在外腿分支 (2) 或 (4) 第一项中，$l$ 为相应的 $k$ 或 $n+1$，只要
$$
                         \Delta_R\, A R^{(1+x')/2}=o(d^{l-1})
$$
就可将这些表同时删去，仍保留正概率和相应下界。外腿方差紧由原窗、(3) 的反馈估计和初值给出。这里尚未给出 (5) 中任意一根后验方向的方差控制。尤其不能对内部张量不付费用地作上述删除。取 $n=3$ 则 (2) 只需初图四阶，(4) 只剩终时五阶，二者的门槛均比[不改各阶相对系数](dose.md#五阶分支)高。
