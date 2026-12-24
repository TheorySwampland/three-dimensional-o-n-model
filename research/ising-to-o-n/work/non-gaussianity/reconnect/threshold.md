# 一次实际访问后的额外桥只付双对数门槛

**研究推导，待复核。** 采用[一次实际访问](palm.md)的三维、固定有限 $N\ge3$、周期磁化率端点 $\beta_*$ 及 $\limsup_R Rg_R>0$，相同的同点双桥 $\Pi$、加第三条普通桥的 $\Pi_+$、普通磁窗 $g,h$ 与 $d_R$。先取热力学极限。令
$$
                  \ell(u)=1+\log\log(e+1/u).
$$
取任意 $0<u\le1$ 且 $d_R\le u^2$。则
$$
         \boxed{\qquad
          \int a\,d\Pi_+
              \le C \ell(u)\int a\,d\Pi+C R b_R u^2
                          \qquad (0\le a\le1).
                 \qquad}                                           \tag{1}
$$
$a$ 只看原来两条桥，可含任意前缀筛选。这里所有窗的高度和盒常数固定。对[同点前缀](atom.md#结论)取 $u=\eta_R$，有
$$
    \boxed{\quad
    \frac1{c_R}\int
       \left(\sqrt{d\mu_R^{(2)}}-\sqrt{d\mu_{2R}^{(2)}}\right)^2
               \le C\big(\eta_R^2\ell(\eta_R)
                                      +\eta_R\varepsilon_R\big).
       \quad}                                                       \tag{2}
$$
$\varepsilon_R$ 仍是该文两种反射替换的误差，本页没有给出其可和性。

## 普通桥的余图方差尾

有限图上先令 $F$ 为非负磁窗，$X=\sqrt2 s^1$，$V=\langle X_F^2\rangle=1$，$d=1-\langle X_F^4\rangle/3$，按 $F\to F$ 普通桥的测度 $\mu$ 读完，$V_q$ 为余图同窗方差。写 $P(t)=\langle e^{t X_F}\rangle$，$M_q(t)=\langle e^{t X_F}\rangle_q$。由[两个实场亲和度 (2)](../plateau/affinity.md#两个实场)，
$$
       \int \left(\sqrt{M_q(t)}-\sqrt{P(t)}\right)^2d\mu
                       \le \tfrac12 t^2 d\,P(t)
                       \le\tfrac12 t^2 d\,e^{t^2/2}.
$$
另一方面，$M_q(t)\ge\cosh(t\sqrt{V_q})$，按偶矩展开或 Jensen 即得。对 $A$ 充分大取 $t=\sqrt A$。在 $V_q\ge A$ 上，$M_q(t)\ge e^A/2$、$P(t)\le e^{A/2}$，因此
$$
             \boxed{\qquad
             \mu(V_q\ge A)\le C A d\,e^{-A/2}.
                  \qquad}                                          \tag{3}
$$
这里 $t$ 随所检验的门槛选取，不能只在固定剂量用一次二阶矩估计。

在格点上取[平移后的大窗](palm.md#证明) $F$ 为固定正倍数的大盒指示乘 $R^{-5/2}$，盖住移动后的全部普通窗。原图方差有正上下界，由所用磁振幅及普通磁核即得。先除以方差平方根再代回 (3)，得到
$$
                \mu_{F F}(V_q(F,F)\ge A)\le C d_R e^{-c A}
                         \qquad(A\ge C).
                                                                    \tag{4}
$$

## 按实际时间加权

对 $g,h$ 如结论，用[标记和整体平移 (3)–(4)](palm.md#证明)得
$$
       \Pi\{V_q(g,h)\ge A\}
              \le C R b_R
                   \int {\cal T}\,\mathbf1_{\{V_q(F,F)\ge A\}}
                                                         \,d\mu_{F F},
       \qquad
          {\cal T}=\frac{\sum_{i\in Q_R}T_i}{R^3 b_R}.
$$
[占用时间的伸指数尾 (3)](power.md#结论)给 $p\ge2$ 时 $\|{\cal T}\|_p\le C p^B$。以 $p=2+2\log(1/u)$ 作 Hölder，右边至多
$$
         C R b_R\,p^B (u^2 e^{-c A})^{1-1/p}
                         \le C'R b_R\,u^2 p^B e^{-cA/2}.
$$
故取 $A_0=C_0\ell(u)$，常数充分大使 $p^B e^{-cA_0/2}\le1$，从 $A_0$ 积至无穷得
$$
              \int (V_q(g,h)-A_0)_+\,d\Pi\le C R b_R u^2.
$$
在前两桥之后读普通桥即得 (1)。若需在有限周期图上操作，只用固定 $R,u$ 对应的一个有限阶 $p$，可先取该阶以上的最小偶阶，使用[占用时间的偶矩](power.md#总递推和求和)再取热力学上极限。式 (4) 的常数对充分大周期一致，$d_R$ 在取上极限前可放大到 $2u^2$。

## 回到前缀

沿用[单侧筛选](atom.md#先在一侧保留筛选)的 $M_b,L_a$。带 $v$ 反射平方中，把去掉第三条桥的那一步换成 (1)，得到
$$
        L_a^2
          \le C\big(\ell(\eta_R)M_{|a|^2}
                           +\eta_R^2+\varepsilon_R^2\big).
$$
这里 $R b_R/c_R$ 有常数上界。该文的[两中心闭合](atom.md#两中心闭合及亲和度)未变，
$$
    M_{|a|^2}\le C \mu_R^{(2)}(|a|^2)/c_R+C\eta_R L_a .
$$
两式合用并吸收，写 $\ell=\ell(\eta_R)$，有
$$
       L_a\le C\left(
          \sqrt{\ell\,\mu_R^{(2)}(|a|^2)/c_R}
                     +\ell\eta_R+\varepsilon_R\right).
$$
取 $a$ 为两份密度的差除以和，按该文末段的 $J$，有 $J\le C\eta_R L_a$ 且 $\mu_R^{(2)}(|a|^2)/c_R\le J$。吸收第一项即得 (2)。
