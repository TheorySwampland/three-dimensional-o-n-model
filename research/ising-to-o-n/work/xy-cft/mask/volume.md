# 法向时间积分后的单腿真变量

**条件定理，研究推导待复核。** 采用[负时间阶](order.md)的三维自由 XY、$\beta_\chi$、W、U、$m>1$ 和单腿 $U_s$。本页另用
$$
         \boxed{\qquad
                      \Delta<\frac{2m}{1+2m}.
                \qquad}                                             \tag{1}
$$
在 $\Delta\le2/3$ 时自动满足。只从已知的 $\Delta<3/4$ 还不能推出 (1)。

## 结论

固定单位法向 $e$。令 $a(x,z)$ 为有界紧支磁窗，$x$ 为切向位置，$z$ 为法向高度。记 $A_z^0=\Phi_0(a(\cdot,z))$ 为把相应切片放在基准零面上的磁迹，$\tau_z$ 表沿法向平移到高度 $z$。则存在 $p>1$ 和 $\nu>0$，使
$$
        \boxed{\quad
            \Psi_e(a)=\lim_{s\downarrow0}
                    \int_{\mathbb R} \tau_z U_s(A_z^0)\,dz
                   \quad\text{强于 }L^p(\Pr).
             \quad}                                                 \tag{2}
$$
误差至多为 $C s^\nu\|a\|_\infty$，极限的 $p$ 阶范数至多为 $C\|a\|_\infty$，常数可依赖支撑盒。这是原场上的真实变量。它线性、内部反号奇，且若 $a$ 的高度支撑在 $(c,d)$，则只读该开带内的磁记录。这里不声称在切向局部可测。

对任一有界 $F$，支在整个窗的支撑以外、与之有正距离，则
$$
              E[\Psi_e(a)F]
                    =\int_{\mathbb R^3} a(x,z)\,
                              \Gamma_{(x,z),e}(F)\,d^2x\,dz .       \tag{3}
$$
右端为[三维外域一次点值](../membrane/outside.md#结论)按相应法向和位置平移后的配对。特别同一 $a$ 在任意伸缩和平移下，$\Psi_e$ 按磁维数 $\Delta$ 变换，旋转时连同法向旋转。

## 分成一批时间鞅差

设 $\|a\|_\infty\le1$，支在 $|z|\le L$ 和固定切向盒。$L$ 取大于一。任意 $s/2\le s'\le s$，写
$$
             V_z=U_s(A_z^0)-U_{s'}(A_z^0),\qquad
                       \alpha=\Delta-1/2.
$$
由[两份上界 (5)](order.md#带外对偶的快慢两界)，对 $1<b<2,\ \epsilon>0$ 及 $s\le c h,\ h\le1$，
$$
       \|V_z\|_b\le C_{\epsilon,b}s^{-\alpha-\epsilon},\qquad
                  \|P_h V_z\|_1\le C s^{m-\Delta} h^{-m}.            \tag{4}
$$
所有积分可取通常强可测版本。固定 $s$ 时，$U_s(A)$ 由同一上片的联合法向得分乘一枚磁迹并投到全中面，故有界切向窗在 $L^2(d^2x)$ 收敛且保持一致有界时，由二点核及高矩插值得到输出在一阶收敛。利用 (4) 所引原式中稍高阶的单腿界，可取 $L^b$ 收敛。于是由简单切片逼近和真场平移的强连续性，$z\mapsto\tau_zV_z$ 在 $L^b$ 中强可测。一般 $a$ 可按 Lebesgue 等价类使用。

置
$$
                  M_z=\tau_z V_z-\tau_{z-h}P_h V_z .
$$
由整面分隔，给定至高度 $z-h$ 的全部过去时 $M_z$ 的条件均值为零。因此对固定 $0\le u<h$，$M_{kh+u}$ 按整数 $k$ 递增构成鞅差。对 $1<b<2$，$b$ 阶矩至多按项相加到常数倍。具体由
$$
         |a+b'|^b\le |a|^b+b\,\operatorname{sgn}(a)|a|^{b-1} b'
                                  +C_b |b'|^b
$$
递推并使用鞅差的条件均值即可。只计 $|kh+u|\le L$ 的项，对 $u$ 积分，用 Minkowski 和 (4)，得到
$$
 \begin{aligned}
       \left\|\int M_z\,dz\right\|_b
          &\le C_{\epsilon,b,L}h^{1-1/b}s^{-\alpha-\epsilon},\\
       \left\|\int \tau_{z-h}P_hV_z\,dz\right\|_1
          &\le C_L s^{m-\Delta}h^{-m}.
 \end{aligned}                                                       \tag{5}
$$
取 $h=s^\lambda$。由 (1)，可以选
$$
                   2\alpha<\lambda<1-\Delta/m .
$$
先使 $b$ 充分接近二，$\epsilon$ 充分小，(5) 两项在一阶均有严格正幂。另一方面未拆的 $\int\tau_z V_z\,dz$ 在 $b$ 阶至多 $C s^{-\alpha-\epsilon}$。插值到充分接近一的 $p>1$ 即有 $C s^\nu$ 界。按二幂求和，并用可比尺度的同一界，得 (2)。

对固定 $s$，积分中的每个读数都属于相应整面芽，故具有所述法向带内可测性，极限保持。内部反号、平移、旋转由得分与磁腿的对称性直接传递。将测试位置扩大 $c$ 倍、磁权乘 $c^\Delta$，特殊共形得分多乘 $c$，同时 $s$ 换成 $cs$，分母抵消。故极限与磁场使用同一场权。

最后若 $F$ 距窗支撑有固定正距 $u$，可将窗切成有限个直径小于 $u/16$ 的小块。对每个非空切片，证明[带外比较 (4)](order.md#带外对偶的快慢两界)时只用它支撑附近的孔误差 (3)，由[三维外域](../membrane/outside.md#结论)直接取 $t$ 为 $u$ 的固定小倍数即可。误差统一于 $z$，故与 (2) 合并给 (3)。该证明恒定法向，未从纵向可测性推出横向局域性。
