# 只在短臂上要求新增两场信息有幂次

**条件定理，研究推导待复核。** 采用[逐级固定线性读数](select.md)及[两个不动场的表](slope.md#表和容许试验)，允许使用[完整物理球谱标签](word.md)的任意一致选择。固定 $\beta>0$、$0\le\nu<1/2$，置
$$
         \kappa=\min(\beta,1/2-\nu),\qquad
                 0\le b<\frac{\kappa}{2(\kappa+\nu)} .
$$
在第 $\ell$ 个角试验和任一检测级 $n\ge1$，以 $h=h_\ell$ 计长度，固定起始表按 $h=1$。在两份实际矩阵态上读[等权场标号](binary.md)的
$$
       \lambda_{\ell n}=I(J:X_n Y_n\mid Z_n),\qquad
       \gamma_{\ell n}=\sup_{E\ge0}
              \frac{|\rho_{\ell n}(P)(E)-\rho_{\ell n}(Q)(E)|}
                              {\rho_{\ell n}(P)(E)+\rho_{\ell n}(Q)(E)} .
$$
$X_n,Y_n$ 是两变化端，$Z_n$ 是**本级**条件端。即使 $n=1$ 也不把条件片留空，除非目标本身是普通互信息。

## 只需两份不等式

若 $P,Q$ 满足
$$
       \boxed{\qquad
        \gamma_{\ell n}\le a\,h^{-\nu} 2^{bn},\qquad
        \sqrt{\lambda_{\ell n}}\le a\,h^\beta 2^{bn},
            \quad\ell\text{ 任意},\quad n\ge1 ,
             \qquad}                                               \tag{1}
$$
则 $|m(P)-m(Q)|\le C_{\beta,\nu,b} a$。

更精确地，取
$$
        2b<\theta<\kappa/(\kappa+\nu),\qquad
        \eta=\kappa-\theta(\kappa+\nu)>0,\qquad
        \zeta=\theta/2-b>0 .
$$
写 $T_{\ell n}$ 为本级矩阵条件信息减去遗忘新增槽后上一级的信息。则
$$
       |c_\ell|\,|T_{\ell n}(P)-T_{\ell n}(Q)|
          \le C_{\beta,\nu,b,\theta}
                         a\, h^\eta \log^{3/4}(e/h)\, 2^{-\zeta n}.
                                                                    \tag{2}
$$
特别在 $\nu=0$ 时，$\beta$ 再小也允许任意 $b<1/2$。第一份不等式可对短臂保持常数，不必有 $h$ 的幂次增益。只有两测量端在**已经读过条件片后**对场标号的新增信息需要增益。

证明令 $C_{\ell n}=I(X_n:Y_n\mid Z_n)$。在两个场上都由[逐级精度](tower.md#四个小量)有 $C_{\ell n}\le C h^2\log(e/h)$。用[等权比较 (1)](binary.md#一个偶函数)于 $C_{\ell n}$ 和 $C_{\ell,n-1}$，再取差，得
$$
      |T_{\ell n}(P)-T_{\ell n}(Q)|
         \le C a\,2^{bn}h^{1+\kappa}\log^{3/4}(e/h).
$$
另一向在四个小条件信息上用[相对序上盖 (1)](weight.md#不计阶数的一块估计)，其中 $t\le C h^2\log(e/h)2^{-n}$，得
$$
      |T_{\ell n}(P)-T_{\ell n}(Q)|
           \le C a\,2^{bn} h^{1-\nu}\sqrt{\log(e/h)}\,2^{-n/2}.
$$
取第一界的 $1-\theta$ 次幂和第二界的 $\theta$ 次幂相乘，代入 $|c_\ell|\le C/h$ 即证 (2)。

## 对每一对场只须有限层

设 $0<a<1/2$。给任意 $\epsilon>0$，在 (1) 中只测
$$
                            h_\ell 2^{-n}\ge a^{1+\epsilon}.        \tag{3}
$$
则对全部被测项仍有 (2)，因为前级仍被测。剩余部分用 $|c_\ell T_{\ell n}|\le C h_\ell\log(e/h_\ell)2^{-n}$，其两场各自的总和不超过
$$
                         C_\epsilon a^{1+\epsilon}\log^2(e/a).
$$
确实对 $h_\ell<a^{1+\epsilon}$ 用完全部 $n$，再按 $h_\ell$ 求和。其余 $h_\ell$ 只须把 $2^{-n}$ 在舍弃段求和为 $O(a^{1+\epsilon}/h_\ell)$。这个余项是 $o(a)$。

因此对一列 $P_i,Q_i$ 的标记词坐标收敛到同一点、$a_i\to0$，若 (1) 在 (3) 的表上有统一常数，则[真实词割线 (4)](weight.md#只按固定词的实际差商读取)成立，只须各固定词差商有极限。这里不再假定该文的加权费用。确实式 (2) 右端除以 $a_i$ 后是固定的可求和上盖，其余项刚已得到 $o(a_i)$。只须各固定检测级的矩阵差商收敛也一样。两场相对序的第一项已保证每个固定级矩阵差商有界，故即使没有事先给定的共同词差商也总可取子列得到逐级公式。
