# 按隐藏资料选择重置支撑

**有限表推导，待复核。** 接[转移到指定取值](tilt.md#单次投影)。仍用真实分数和真实参考，允许在壁的外侧依照尚未公开的读数来选择支撑。须保留本格私有核条件。依照完整后缀的选择一般不能立刻作为可读乘子传给下一步。

## 一次转移

沿用该文 $B,U,m,p,\nu,G,\xi$ 及 $\kappa_*$。在给定 $B$ 后，$E$ 表真实均值。$G$ 与 $m$ 可以从 $\xi$ 读出，后者给出 $U$ 的条件概率；给了 $W,\xi$ 后仍用 $L$。取任意按 $\xi$ 选择的概率向量 $\gamma$，令
$$
   A=(E G)(p-\nu),\qquad Q=E[\gamma m^\mathsf T]\,
                                  \operatorname{diag}(p)^{-1}.
$$
$Q$ 按列随机，且每一列均不小于 $\kappa_* E\gamma$。因此在总和零的实向量上，$Q$ 的一范数算子界至多 $1-\kappa_*$。它有唯一总和为一的非负固定向量 $\lambda$，可由从任意概率向量迭代得到。令
$$
     x=\sum_{j\ge0}Q^j A,\qquad
     k=\operatorname{diag}(p)^{-1}(x+c\lambda),
             \qquad \nu^\mathsf T k=0 .
$$
这唯一决定 $c$，因为 $\nu^\mathsf T\operatorname{diag}(p)^{-1}\lambda\ge\kappa_*$。于是
$$
  \left(\operatorname{diag}(p)-E[\gamma m^\mathsf T]\right)k=A,
       \qquad \|k\|_\infty\le C_{\kappa_*}|E G|\|p-\nu\|_1.
$$
取
$$
        a_u=m_u k_u-G(m_u-\nu_u)-\gamma_u(m\cdot k).
$$
逐 $\xi$ 有 $\sum a_u=0$，而 $E a_u=p_u E G-E[Gm_u]$。所以仍满足[真实转移 (1)](../leaf/variance.md#允许的转移)。下一步向外离开时，可按真实条件公式把 $a_U/L_U$ 换成
$$
 \boxed{\qquad
    \frac{a_U}{m_U}
        = k_U-G\frac{m_U-\nu_U}{m_U}
              - \frac{\gamma_U}{m_U}(m-\nu)\cdot k.
      \qquad}                                                       \tag{1}
$$
首项已由 $B,U$ 给定，可按[真实外端误差](response.md#转换到一枚增量)处理。末项绝对值至多 $C_{\kappa_*}\gamma_U\|m-\nu\|_1\,|E G|\|p-\nu\|_1$。这里 $\gamma$ 自己可以使用 $m$ 乃至全部 $\xi$。没有假定 $E[\gamma(m\cdot k)]=0$。

## 所有其余位置都已给时

在[稀疏批](batch.md#同一层的一个稀疏批)的同一份真实联合表上，记 $Y$ 为最初的公用记录。给每个 $i$，用
$$
     p_i^{\rm all}(u)=P(U_i=u\mid Y,U_{\ne i}),\quad
           h_i=\|p_i^{\rm all}-\nu_i\|_1 .
$$
以 $m_i$ 表给本地壁后的核，记 $b_i=\|m_i-\nu_i\|_1$。由于其它位置都在本格墙外，$p_i^{\rm all}=E[m_i\mid Y,U_{\ne i}]$。再给完整的 $U_i$，后验中每个原质量乘上 $m_i(U_i)/p_i^{\rm all}(U_i)\ge\kappa_*$。故在同一条件上有
$$
                 h_i\le \kappa_*^{-1}E[b_i\mid Y,U].
$$
由[局部指数矩 (6)](batch.md#同一层的一个稀疏批)，对 $0<t\le c_1 r$，
$$
      E\exp\left(t\sum_i h_i\right)
                  \le \exp(C l e^{-cr/2}),                         \tag{2}
$$
其中 $l$ 是此批大小。对任意事后选出的 $m$ 个位置 $J$，
$$
            E\prod_{i\in J}h_i
                        \le (C/r)^m\exp(C l e^{-cr/2}).
$$
按和的算术均值上盖乘积，再用 $x^m\le (m/(et))^m e^{tx}$ 即得。

在第 $i$ 步的 $\xi$ 中若能同时保留全部其余位置，则 (1) 可让 $\gamma$ 集中在使 $p_i^{\rm all}(u)/\nu_i(u)$ 最大的首个取值。还可取其它任何按 $U_{\ne i}$ 选出的取值。但 (1) 中的 $p$ 仍是**此前缀**下的核。若当前 $B$ 确为 $Y,U_{\ne i}$，末项中的 $\|p-\nu\|_1$ 恰好是 $h_i$。对更短的前缀，只得到 $E[h_i\mid B]$ 上盖 $\|p-\nu\|_1$。特别地，若选择值用到更晚才给的读数，前往下一位置的条件平均还可能先对该选择作平均。不能仅用 (2) 断言所有不同前缀的乘积也有同样的界。

## 按代价作选择

另一个不需要前缀相同的结论只用于单次选择。给定 $B$，令 $C(u,\xi)$ 为每个 $u$ 的非负代价，$\gamma$ 集中在使它最小的首个 $u$。则 (1) 的最后一项 $E_1$ 有
$$
          E\big[|E_1|C(U,\xi)\big]
                 \le C_{\kappa_*}|E G|\|p-\nu\|_1
                       E\left[\|m-\nu\|_1 \min_u C(u,\xi)\right].
$$
因为给定 $\xi$ 后分母 $m_U$ 被真实概率消去。这里即使 $C$ 用到全部 $\xi$ 也没有另付选择数。用于未来代价时，须先验选好 $C$，不能用依赖本次求出的 $k$ 的循环规定。
