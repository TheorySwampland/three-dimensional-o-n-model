# 几何缩小的代价只需在一个母格内检验

**条件推导，待复核。** 使用[逐层单格树](tree.md)，$Q$ 带号，$P$ 真实，$\delta\downarrow0$。所需额外输入是下面的真实分解和归一量上盖。它们未由单字母正底推出。

## 一个母格的分解

在每个树节点的真实 $P$ 上，$X$ 为当前活跃的一枚字母，$Y$ 不含最外层 $Z$。令 $f=f(X,Y)$ 在给定 $Y$ 后居中，$\|f\|_\infty\le1$。要求 $a(U,Y)=E[f\mid U,Y]$ 有
$$
            a=\sum_{i\in J_b} h_i(U,Y),\qquad
                       E[h_i\mid U_{\ne i},Y]=0 ,
$$
且
$$
               \sum_{\rm 内部}\|h_i\|_\infty\le L_1,\qquad
               \sum_{\rm 边缘}\|h_i\|_\infty\le L_0 .               \tag{1}
$$
写 $L=L_0+L_1\ge1$。每一组求和后才要上界。允许依 $f$、位置及历史规则选择分解。

给定 $\lambda\ge0$ 和 $1<p\le2$，设 $\gamma$ 来自[中途分隔 (1)](tree.md#真实一侧的中途分隔)，$\gamma_0$ 来自[末端 (2)](tree.md#带号一侧的末端)。假定存在 $\theta\in(0,1)$、$0<h\le\gamma b/p'$ 和 $\alpha>0$ 满足
$$
 \begin{aligned}
      e^{h\theta+\lambda}(L_0+L_1 e^{-h})&<1,\\
   \gamma_0 b\theta-\log L&>1/\alpha,\qquad
                 \alpha(\log L+p\lambda)<p-1 .
 \end{aligned}                                                     \tag{2}
$$

在深度 $n=\lceil\alpha\log(1/\delta)\rceil$ 内所有路径、所有 $0\le j\le n$ 上，要求[混合矩](contrast.md)满足
$$
                    A_j\le C(1+m)^a e^{\lambda j}.                 \tag{3}
$$
$m$ 为初始半宽，$a$ 固定。第 $j$ 步将母格换为全部子格后用 $A_{j+1}$。这要求的体积只是 $O_b(m^3+n)$，最细单位却可为 $\delta$ 的正幂。

## 归一混差

若上述输入成立，任一初始双端测试有
$$
              \limsup_{\delta\to0}
                |\mathcal J(f,g;Y)|\le C' e^{-\eta m}              \tag{4}
$$
其中 $\eta>0$ 与 $m$ 无关，$g=g(Y,Z)$ 任意且模至多一。极限时初始 $m$ 固定，允许每个 $m$ 有单独的参数门槛。

证明中每次将 $h_i$ 除以自己的上确界，零项删去，沿路径用所除的范数乘积为权 $w_\pi$。由 (1) 逐层有
$$
       \sum_{|\pi|=j}w_\pi\le L^j,\qquad
       \sum_{|\pi|=j}w_\pi e^{-h k_j(\pi)}
                                   \le (L_0+e^{-h}L_1)^j .
$$
对第 $j$ 层用[保留全部其它格 (4)](contrast.md#用整份同层记录作条件的版本)，$g$ 可固定为原函数，因为全部旧条件保留。中途误差中含 $e_j^{1/p'}$ 的项求和至多
$$
       C(1+m)^a e^{-\gamma m/p'}
                        \sum_{j\ge0}(e^\lambda(L_0+e^{-h}L_1))^j .
$$
各处含 $\delta^{p-1}$ 的余项连同终点同类项合计至多
$$
               C_m \delta^{p-1}(1+n)(Le^{p\lambda})^n=o_m(1).
$$

对 $k_n\ge\theta n$ 的所有路径用[双端子式 (1)](contrast.md#双端测试)和[报告树终点 (2)](tree.md#带号一侧的末端)，余下的贡献至多 $C_m\delta^{-1}(L e^{-\gamma_0 b\theta})^n=o_m(1)$。对 $k_n<\theta n$ 直接用[通用估计 (2)](contrast.md#双端测试)，贡献除已计费的余项外至多
$$
                 C_m(e^{\lambda+h\theta}(L_0+e^{-h} L_1))^n=o_m(1).
$$
于是得 (4)。

## 在真实极限上读出根差

取初始表逐固定盒趋于正的 $q=q_{P_*}$，并假定 $D=(Q-P)/\delta$ 在每个固定盒有极限，记相对于 $q$ 的密度为 $S_m$。由 (3)，$\|S_m\|_{L^p(q)}\le C(1+m)^a$，且 $S_{m-1}=E[S_m\mid X,Y]$。下文 $E$ 均用 $q$。则
$$
   T=S_m-E[S_m\mid X,Y]-E[S_m\mid Z,Y]+E[S_m\mid Y]
                   \quad\text{满足}\quad \|T\|_1\le C e^{-\eta' m}.
                                                                    \tag{5}
$$
事实上对 $f(X,Y),g(Z,Y)$，模各至多一，不必居中。把 (4) 用于 $\frac12(f-E[f\mid Y])$，取极限得
$$
       |E[S_m(f-E[f\mid Y])(g-E[g\mid Y])]| \le 2C'e^{-\eta m}.
$$
有限表中先用 $P$ 居中，固定盒上按概率连续性即可换成 $q$。而
$$
 \begin{split}
 E[T f g]= E\big[S_m(&fg-f E[g\mid X,Y]\\
                      &-g E[f\mid Z,Y]+E[fg\mid Y])\big].
 \end{split}
$$

括号内与双中心化乘积相差的 $p'$ 阶范数为 $O(e^{-c m/p'})$，逐项用[完整报告环](../relative/matched.md#结果)及有界性插值。第 $m$ 盒的矩上盖可被较小指数吸收。取 $f$ 为根字母指标，$g$ 为固定根值后 $T$ 的符号，按根值求和得 (5)。字母数只在初层付一次。

由单字母正底，改变根的算子在 $L^1(q)$ 一致有界。对 $T$ 取根字母 $c$ 和参考值的差，后两项消失，故[根差](../armmotion/rectangle.md#假设和结论)满足
$$
       \|\nabla_c S_m-\nabla_c S_{m-1}\|_{L^s(q)}
                                  \le C_s e^{-c_s m},\qquad 1\le s<p .
$$
这里用同一单点正底对 $p$ 阶取多项式上盖，再插值。

(2) 的用途是允许少数层碰到边缘。举例而言，若一族倍率有共同的正分隔率且 $\lambda=O(\log b)$，有 $L=b^{O(1)}$ 及 $L_0\le b^{-C_0}$，则取 $\theta=1/2$、$h=C_1\log b$，先按 $L$ 与 $\lambda$ 取足够大的 $C_1$，再令 $C_0$ 充分大即可选 $\alpha$。实际使用只须固定一份满足 (2) 的规则。没有从真实匹配分隔得到这些最坏历史的分解常数。
