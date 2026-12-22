# 只在最先满足倍增的轴距添加辅助偶极

**研究推导，待复核。** 三维零场最近邻铁磁单位球面模型，固定任意有限整数 $N\ge2$。在[周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态工作。用[任意分量的逐腿界](../../large-charge/tensorhardy.md)的记号 $C(P),G,K,g,k,X$，$z=s^1+\mathrm i s^2$。$C$ 中的带号格点表示一枚 $z$ 或 $\bar z$ 标签，同点异号也不约去。写
$$
       b_d=\sqrt{k(d)},\quad D(d)=\sqrt{g(\lfloor d/4\rfloor)},
       \qquad B(d)=\max_{1\le l\le d}(l/d)^\rho b_l .
$$
下文可固定任意 $0<\rho<\infty$。没有磁场 Wick 假设。

## 分离多点

取固定数目 $n\ge2$ 的普通端或双荷端，同一双荷端表示两枚同号标签，位置为 $x_i$。取 $d_i$ 为到最近其它中心的最大范数距离，下截为一，并可逐点再向下截短到正整数。则
$$
 \boxed{\quad
          0\le C(P)\le C_{N,n,\rho}
                     \prod_{\rm 普通} D(d_i)\prod_{\rm 双荷} B(d_i).
 \quad}                                                            \tag{1}
$$
与[原来的 (2)](../../large-charge/tensorhardy.md#结论)相比，$J(d)$ 改成只用二荷轴值的平滑上界。这对于单个距离的估计有用，不替换该文去掉平滑损失的平方和估计。

先列出[多个辅助偶极的分母](../../large-charge/tensorhardy.md#多个辅助偶极的分母)及[逐腿权递推](../../large-charge/tensorhardy.md#从标签交换到逐腿权)实际需要的输入。对足够大的双荷距离 $d$，若取二进 $r$ 满足
$$
   64\le r\le d/64,\quad g(r/16)\le C_* g(r),\qquad
                            g(r)\ge L D(d)^2 ,
                                                                    \tag{2}
$$
则此双荷在 (1) 的上界中可付
$$
                     b_{r/64}\,\frac{D(d)}{\sqrt{g(r)}} .          \tag{3}
$$
常数允许依赖固定 $C_*$。$L$ 先按 $N,n$ 选充分大。理由如下。取辅助点 $v=x+r e_1$，记 $A=g(r),\,B'=b_{r/64}$。原文的[轴点链 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)只用 (2)，反射辅助三腿的 (9) 另需 $g(4r)\gtrsim A$，这由 (2) 和轴向对数凸性给出。各点的辅助偶极值为 $A$，不同中心的普通配对至多为 $D(d_i)D(d_j)$，从而可用 (10) 消去全部偶极分母。递推中带辅助腿的双荷付 $B'$，普通辅助腿付 $\sqrt A$，无辅助腿的双荷付 $B'D(d)/\sqrt A$。后一增益来自另一张表的孤腿，保留它正是原文递推最后四种交换的目的。各处选距可不同。(2) 无法取距的有界小 $d$ 按原文拆成两根普通端，因 $b_1>0$，可改用 $C B(d)$。这些步骤均由[标签交换](../../large-charge/labelexchange.md)及反射正性给出。

由[单点轴值的尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)，$g(s)\le C(r/s)g(r)$ 于 $1\le r\le s$。该处的任意中心化单点标量版本适用于这里的 $s^1$，因为[端点态](../../continuity/endpoint.md)平移混合并有各所需反射。可取小常数 $\kappa\in(0,1/64]$，使 $r_0$ 为不大于 $\kappa d$ 的最大二次幂时，$g(r_0)\ge L D(d)^2$。依次试
$$
      r_j=r_0 16^{-j},\qquad r_j\ge64 .
$$
取固定 $C_*>16^{2\rho}$，并使 $g(t/16)\le C_* g(t)$ 于 $64\le t<1024$ 的二进数。取第一个满足 (2) 的 $r=r_j$，必有这样的值。在此前每个半径，普通轴值向内放大的因子都超过 $C_*$。所以
$$
 \begin{aligned}
      g(r)&\ge C_*^j g(r_0),\\
      b_{r/64}D(d)/\sqrt{g(r)}
          &\le (64d/r)^\rho B(d)\, C_*^{-j/2}
                       \le C_{\kappa,\rho} B(d).
 \end{aligned}                                                     \tag{4}
$$
得到 (1)。同一选择还有
$$
       B(r)\,\sqrt{g(\lfloor d/4\rfloor)/g(r)}\lesssim B(d).
                                                                    \tag{5}
$$
这里 $B(r)\le(d/r)^\rho B(d)$。允许把 $\kappa$ 进一步减小固定倍数。

## 二荷纪录处的普通轴值

设 $R$ 二进，$B(R)\le C_0 b_R$。则对任意固定 $0<c<C<\infty$，
$$
           g(tR)\asymp_{c,C,C_0,\rho} g(R),
           \qquad b_{tR}\asymp_{c,C,C_0,\rho} b_R
                                      \quad(c\le t\le C).            \tag{6}
$$
半径取整。二荷比较向内用假设、向外用对数凸性即可。为证普通轴值比较，取两个异号双荷在 $0,Re_1$，两端都用上面的 $r$。由 (3)，
$$
                    b_R^2\lesssim b_{r/64}^2\,g(R/4)/g(r).
$$
从而 $g(r)/g(R/4)\lesssim C_0^2(64R/r)^{2\rho}$。又 $g(r)\ge C_*^j g(r_0)$，且 $r_0\asymp_\kappa R$。于是
$$
        \frac{g(r_0)}{g(R/4)}
              \lesssim_{C_0,\kappa,\rho} (16^{2\rho}/C_*)^j .
$$
右边有界，左边至少一。这同时限制了所选指标 $j$。取 $\kappa$ 足够小使 $r_0\le cR/2$，用普通轴向的对数凸性将 $R/4$ 与 $r_0$ 间的比较向外延长，即得 (6)。

这里尚未把 $g(R)$ 和 $X_R/R^3$ 比较。为此要在距离相差任意倍率时保留一根完整的普通远腿，见[远端壳平均](average.md)。
