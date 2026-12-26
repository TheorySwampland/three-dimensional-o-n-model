# 每个尺度的法向角流和横向谱

**研究推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，用[真实角流与整数流的号](../kelvin/transverse.md)。$K_{ij}(x)$ 为无源整数净流在键中点约定下的协方差，异键上等于真实角流二点的负值。$A(r)$ 为法向轴值 $K_{11}(n e_1)$ 的正转移插值，$\xi_i=2\sin(p_i/2)$，$\ell=|\xi|^2$。使用[正质量表示](../kelvin/flux.md#两种表示)的 $\sigma,M$。不要求 W。

## 统一双边界

有
$$
 \boxed{\begin{aligned}
       A(r)&\asymp r^{-4} && (r\ge2),\\
       \sigma((0,t])&\asymp t^2 && (0<t\ll1),\\
       M(s)&\asymp s^{-1/2} && (0<s\ll1),\\
       c|p|\,\Pi_{\xi^\perp}
               &\preceq \widehat K(p)
                        \preceq C |p|\,\Pi_{\xi^\perp}
                      &&(0<|p|\ll1).
 \end{aligned}}                                                    \tag{1}
$$
原来[正下密度尺度上的法向下界](../screen/record.md#结论)在这里逐半径成立。还没有证明 $r^4 A(r)$ 有极限。

上界 $A(r)\lesssim r^{-4}$ 由[原格混合核 (1)](../channel/mixed.md)和正转移单调性。若下界失败，先取整数 $L\to\infty$ 使 $L^4 K_{11}(Le_1)\to0$，再取一份磁聚点 $\Phi$。格轴零点若在某个有限半径出现，正转移亦给如此一列。由[流的逐聚点极限](current.md#结论)，
$$
               -\langle J_{\Phi,1}(0)J_{\Phi,1}(e_1)\rangle=0 .
$$
关于 $x_1=1/2$ 作反射 Cauchy，以任意两枚支在远侧且支撑互离的磁窗作测试。流按一形式反射变号。固定流点可先在两侧互离小窗取平均再缩到点，由[分离核的解析性](../screen/rotation.md#局部核与正转移)即可。故单流与双磁点的配对在这个开集中为零。平移及解析延拓给一切互离位置为零，任意流方向同理。对两枚不同内部实分量的非负互离磁窗，以梯度包住第一枚而不包第二枚，代入[内部 Ward 等式 (3)](../screen/source.md#任意重叠时的内部-ward-等式)。左侧为零而右侧是严格正的磁二点积分乘一个符号，矛盾。两整数间用 $A$ 的单调性即可。

由[恢复径向标量](../kelvin/flux.md#恢复径向标量)，存在 $\epsilon>0$ 使
$$
       \pi r^3 A(r)=
          \int(r+m^{-1})e^{-rm}\,d\sigma(m)+O(r^{-1-\epsilon}).
                                                                    \tag{2}
$$
以 $d\lambda=m^{-1}d\sigma$ 写，则 $r\int(1+rm)e^{-rm}d\lambda\asymp1$。取 $m\le1/r$ 得 $\lambda((0,t])\le Ct$，可由总质量有限放宽到全部 $t>0$。对上式分别删去 $m<\eta/r$ 与 $m>B/r$，第一段至多 $C\eta$，第二段按二进段求和至多 $C B^2 e^{-B}$，$B\ge2$。故固定 $\eta$ 小、$B$ 大时，中间带的 $\lambda$ 质量至少 $c/r$，$\sigma$ 质量至少 $c'/r^2$。取 $r=B/t$ 得第二式。第三式用 $m\le1$ 上的核 $\asymp m^{-1}/(s+m^2)$ 与 $\lambda$ 的两侧界直接积分即可。由[小动量张量式](../kelvin/flux.md#低频精度)，主项为 $\ell M(\ell)\Pi_{\xi^\perp}$，误差 $O(|p|^{1+\epsilon})$。整数净流散度为零，故余项也在 $\xi$ 上消失。这给出最后的矩阵序。

## 每份场律的质量测度

沿格距 $1/L$ 实现的磁聚点 $\Phi$，记
$$
 A_\Phi(r)=-\langle J_{\Phi,1}(0)J_{\Phi,1}(r e_1)\rangle,\qquad
                  \sigma_L(D)=L^2\sigma(D/L).
$$
有仅由 $\Phi$ 决定的正测度 $\sigma_\Phi$，使 $\sigma_L\to\sigma_\Phi$ 于 $(0,\infty)$ 上的模糊拓扑，且对任意 $r,t>0$，
$$
   \boxed{\quad
      \sigma_\Phi((0,t])\asymp t^2,\qquad
      \pi r^3 A_\Phi(r)=
         \int (r+m^{-1})e^{-rm}\,d\sigma_\Phi(m).
     \quad}                                                        \tag{3}
$$
确实 $\sigma_L((0,t])\le Ct^2$ 一致，取子列极限后在连续点有相应下界，再取邻近的严格内部连续点。小质量尾在 (3) 中至多 $C\eta$，大质量尾指数小。于是在 (2) 中取 $Lr$ 再乘 $L$，$L^4 A(Lr)$ 的极限由[逐聚点角流](current.md)及整数轴的单调插值给出。为见唯一性，设
$$
                  U(r)=\int e^{-rm}m^{-1}d\sigma_\Phi(m).
$$
(3) 给 $U-rU'=\pi r^3 A_\Phi$，而 $U(r)\lesssim1/r$。两个解之差为常数乘 $r$，只能为零。Laplace 唯一性确定测度。此推导也给 $\sigma_\Phi$ 随磁聚点连续。

特别，对任意实紧支光滑一形式 $f$，其[整数流极限](../screen/source.md#纯流的随机分布)满足
$$
       E|\mathcal I_\Phi(f)|^2=
       \int_{\mathbb R^3}
            \left(2|p|^2\int\frac{d\sigma_\Phi(m)}
                                       {m(|p|^2+m^2)}\right)
            |\Pi_{p^\perp}\widehat f(p)|^2\frac{d^3p}{(2\pi)^3}.
                                                                    \tag{4}
$$
在非零频率 $p$，由原格张量式取 $L\widehat K(p/L)$ 得上式乘子的极限。只需把 $L^{-1}M(\ell(p/L))$ 中 $m\in(0,1]$ 的两因子分别换成 $2/m$ 与 $(|p|^2/L^2+m^2)^{-1}$，误差由[低频精度](../kelvin/flux.md#低频精度)趋零，$m\ge1$ 的项为 $O(1/L)$。质量测度的上界控制换元后的两尾。对空间带内的缩放格动量，$L\|\widehat K(p/L)\|\le C|p|$ 由 (1) 及原格核绝对可和性。边积分测试的格 Fourier 变换乘 $L^{-2}$ 后趋于 $\widehat f$，在缩放基本胞内以 $C_N(1+|p|)^{-N}$ 为界，对各坐标重复格上分部求和即可。因此可取积分极限，二阶矩也按共同源收敛。式 (4) 的乘子在横向与 $|p|$ 两侧可比，常数不依赖 $\Phi$。
