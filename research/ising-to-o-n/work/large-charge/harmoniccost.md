# 相遇量要支付普通二点谱的相对降幅

在三维零场最近邻铁磁 XY 中，固定 $\beta=\beta_\chi$，先取自由边界热力学极限。记 $z_x=e^{i\theta_x}$，
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 H_{ab}(x)=\langle z_a z_b\bar z_x^2\rangle .
$$
这些量非负。记 $g(l)=G(le_1)$，$k(l)=K(le_1)$，$Q_l=[-l,l]^3\cap\mathbb Z^3$，$X_l,Y_l$ 为 $G,K$ 在 $Q_l$ 的和，$a_l=X_l/|Q_l|$。置
$$
 M_l=\frac{\sum_{u\in Q_l}z_u}{\langle|\sum_{u\in Q_l}z_u|^2\rangle^{1/2}},
 \qquad P_l=\sum_{x\in Q_l}\langle M_l^2\bar z_x^2\rangle^2 .
$$
$P_l$ 是[两流相遇公式](encounter.md)中的共同访问一阶矩所对应的量。以下用[两套反射估计](spectralsum.md)的 $S_j,d_j,D_j$，取 $\nu=1$。假设沿全部二进半径有
$$
 S_{j+1}/S_j\to1 .                                                    \tag{1}
$$
允许 $S_j$ 趋于零。设
$$
 p_j=P_{2^j},\quad w_j=2^{3j}k(2^j),\quad
 W_j=\sum_{i\ge0}2^{-\delta|i-j|}w_i,\qquad \delta=1/16 .
$$
则存在常数 $C$，对任意 $N\ge0$，
$$
 \boxed{\quad
 \sum_{j=0}^N\frac{p_j}{W_j}
 \le C\left(1+\log\frac{S_0}{S_{N+1}}\right).
 \quad}                                                              \tag{2}
$$
该估计比逐项 $p_j=o(W_j)$ 多给出全部尺度的累计上界。[排除非零红外振幅](residuezero.md)将把它同反方向的荷二估计合用。全部常数独立于尺度，可以依赖固定模型。

## 归约到相遇量的局部最大值

列出所用的研究稿输入。由[轴谱比较](exponent.md)及[平坦谱的后果](projectionlimit.md)，$S_j\asymp 2^j a_{2^j}$，且由 (1) 对每个 $\epsilon>0$，
$$
 1\le S_i/S_j\le C_\epsilon 2^{\epsilon(j-i)}\quad(i\le j),\qquad
 G(x)\asymp a_l\quad(l\le |x|_\infty\le 4l).
                                                                    \tag{3}
$$
第一式逐项相乘即可。第二式可由 $g(|x|_1)\le G(x)\le g(|x|_\infty)$ 及 $X_{Dl}-X_{12l}\gtrsim X_l$ 得到，后式取固定充分大的 $D$，用对每个固定二进倍率的谱比趋于一。又 $Y_l=l^{o(1)}$，见[界面预测的尺度选择](interfaceprediction.md#尺度与半空间)，故 $w_j\le C Y_{2^j}$ 给出 $W_j<\infty$，$W_i/W_j\le 2^{\delta|i-j|}$。由[三点消失式 (8)](projectionlimit.md)取截断 $n=2j$，其权 $2^{-|i-j|/2}$ 由这里的权控制，故 $p_j\le C W_j$。

取 $\eta=1/4$。称 $j$ 满足最大值条件，若
$$
 p_i\le 2^{\eta |i-j|}p_j\qquad(i\ge0).
$$
将证所有这些 $j$ 满足
$$
 \boxed{\qquad p_j/W_j\le C D_j/S_j .\qquad}                          \tag{4}
$$
这就足够。事实上对任意 $j$，使 $2^{-\eta|i-j|}p_i$ 最大的 $i$ 存在且满足最大值条件，由三角不等式可见。故
$$
 p_j/W_j\le C\sum_{i\ge0}2^{-(\eta-\delta)|i-j|}D_i/S_i.
$$
由 (3) 取 $\epsilon<1$，$D_i/S_i$ 一致有界，且
$$
 \sum_{i\le N} D_i/S_i
 \le C+C\sum_{i\le N}d_i/S_i\le C+C\log(S_0/S_{N+1}).
$$
第一步用 $2^{-i}/S_i\le C 2^{-(1-\epsilon)i}$ 及同一几何和，第二步用 $1-t\le-\log t$。将卷积对 $j\le N$ 求和，$i>N$ 部分总贡献至多常数。即得 (2)。

## 以实际的三点强度定标

反设 (4) 不成立。取满足最大值条件的 $j\to\infty$ 使
$$
 D_j/S_j=o(p_j/W_j),\qquad R=2^j .
$$
在 $(\mathbb R^3\setminus\{0\})^2$ 上置
$$
 T_R(u,v)=\frac{H_{\lfloor Ru\rfloor,\lfloor Rv\rfloor}(0)}
                  {a_R R^{-3/2}\sqrt{p_j}} .
$$
与用 $W_j$ 定标相比，这要允许放大越来越多倍。以下给出保证非零极限的控制。

记 $a=\lfloor Ru\rfloor,b=\lfloor Rv\rfloor$，令 $Rr\le Rs$ 为 $1\vee|a|_\infty,1\vee|b|_\infty$ 排序后的值。固定 $\epsilon=1/16$。有
$$
 0\le T_R(u,v)\le
 C s^{-1}\max(1,s^{-\epsilon})\,r^{-3/2}
                         \max(r^{\eta/2},r^{-\eta/2}).               \tag{5}
$$
对不为零的两端，使用[同窗比较 (4)](shellcost.md#把固定端的访问换成同窗访问)。当 $l=2^i$ 且 $l\le |a'|_\infty,|b'|_\infty\le4l$，由 (3)，
$$
 \rho(a',b')^2:=\frac{H_{a'b'}(0)}{G(a')G(b')}
 \le C\,\frac{\sqrt{p_{i+5}}}{l^{3/2}a_l}.
$$
由[背景矩阵三角不等式](weightaxis.md#格点输入)，$\rho$ 沿任意链次可加，包括重复点。具体地 $1-\rho^2$ 是单位球内向量的 Gram 矩阵，给链上每个位置补独立正交分量使之单位化，再用距离的三角不等式。沿第一坐标射线插入各个 $2^i e_1$，从 $i_0=\lfloor\log_2(Rr)\rfloor$ 到 $\lfloor\log_2(Rs)\rfloor$。首尾分别连近端、远端。上式中 $\sqrt{p_{i+5}}\le C\sqrt{p_j}2^{\eta|i_0-j|/2}2^{\eta(i-i_0)/2}$，而
$$
 \frac{2^{3i_0/2}a_{2^{i_0}}}{2^{3i/2}a_{2^i}}
 \le C 2^{-(1/2-\epsilon)(i-i_0)} .
$$
故对 $\rho$ 的上界是收敛几何和。平方后乘回两个 $G$，近端的 $G$ 抵消 $a_{2^{i_0}}$，远端的 $G$ 至多为 $C a_R s^{-1}\max(1,s^{-\epsilon})$，得到 (5)。若近端为零，直接用 $H_{0b}(0)=G(b)$ 及 $p_j\ge p_0 2^{-\eta j}$，同样成立。

在双穿孔区域取局部弱星收敛子列，记极限为 $T$。它非负、对称，满足 (5) 的连续版，$r,s$ 可换为 $|u|,|v|$ 中的较小、较大欧氏长度，只需调整常数。在任意固定有界区域，(5) 还给出与 $R$ 无关的可积控制，因为 $r,s$ 至少为相应连续半径的固定倍，两个奇性指数均小于三。极限非零。事实上由平移、非负性及 $\langle|\sum_{Q_R} z_a|^2\rangle\asymp R^6 a_R$，
$$
 \sqrt{p_j/|Q_R|}\le\max_{x\in Q_R}\langle M_R^2\bar z_x^2\rangle
 \le \frac{C}{R^6 a_R}\sum_{a,b\in Q_{2R}}H_{ab}(0).
$$
故 $T_R$ 在固定大盒上的积分有正常数下界，删去两个原点附近的小管后仍有一半下界。

## 只对能单独隔开的腿使用拉普拉斯估计

以 $\mathcal Z_j(f)=Z_j(f)/\sqrt{R a_R}$ 记方差量级为一的窗，$Z_j$ 如[两套反射估计](spectralsum.md)。若某个有符号坐标把 $u$ 严格隔在 $0,v$ 之外，选一张具有二进有理坐标的中间平面。对充分大的 $j$ 这是整格点反射面。取支撑于两点充分小邻域的实光滑测试 $f,h$，且 $u,v\ne0$。由该文 (1) 及 (3)，
$$
 \|\mathcal Z_j(\Delta f)\|_{\rm refl}
 \le C_f\sqrt{D_j/S_j}
 =o\big(\sqrt{p_j/W_j}\big).
$$
这里平方范数是观测与镜像共轭的期望，常数可依赖平面。另一侧满足
$$
 \|\bar z_0^2\mathcal Z_j(h)\|_{\rm refl}\le C_h R^{-3/2}\sqrt{W_j}.
$$
确实，先对单项 $\bar z_0^2 z_y$ 取反射平方范数，四个位置彼此相距至少固定倍数的 $R$。由[逐腿反射 (2)](pointmirror.md)，它至多为 $C k(\lfloor cR\rfloor)a_R\le C R^{-3}W_j a_R$。最后一步取 $W_j$ 中相应的固定偏移项。再按反射范数三角不等式求和便得。

于是
$$
 \langle\bar z_0^2\mathcal Z_j(\Delta f)\mathcal Z_j(h)\rangle
 =o(R^{-3/2}\sqrt{p_j}).
$$
左边除以 $R^{-3/2}\sqrt{p_j}$ 恰为 $T_R$ 对 $\Delta f\otimes h$ 的格点和，因局部一致上界可换成积分，误差趋零。故在上述能隔开的开集上有 $\Delta_u T=0$，交换两腿亦然。这里仅对单个磁窗用到了反射范数的小量，无需磁四点趋于 Wick 公式的速度。

## 用外域调和性排除非零极限

取连通外域
$$
 \mathcal O=\{(u,v): |u|>4|v|>0\}.
$$
在该域上总能隔开 $u$，故 $\Delta_u T=0$。还可把 $\Delta_v T=0$ 延拓到整个 $\mathcal O$。确实，给定 $v_0\ne0$，取充分小的邻域 $V$，固定 $h\in C_c^\infty(V)$。则
$$
 u\longmapsto \int T(u,v)\Delta h(v)\,dv
$$
在 $|u|>4\sup_{v\in V}|v|$ 上按分布调和。选一个使 $v_0$ 相应坐标严格为正的有符号方向，在相反方向远处的一小球内可以单独隔开 $V$，故上式为零。调和函数唯一延拓使之在整个连通外域为零。缩小 $V$，用局部张量积测试即得断言。于是六维 Laplace 算子也消灭 $T$，可取光滑代表。

固定 $v\ne0$，在 $t>4|v|$ 对 $T(t\omega,v)$ 作单位球面平均。径向调和方程及 (5) 的远处衰减给出平均值 $A(v)/t$。这里 $A\ge0$ 在整个三维穿孔空间调和，因为在每个小邻域都可固定足够大的 $t$，使用 $\Delta_v T=0$。式 (5) 给
$$
 0\le A(v)\le C |v|^{-3/2+\eta/2}\qquad(|v|\ge1).
$$
它在无穷远为 $o(1/|v|)$。再对 $v$ 作球面平均，只可能是恒零的 $a+b/|v|$。由非负性，先得 $A=0$，再得 $T$ 在 $\mathcal O$ 为零。

最后对任一固定紧环带中的 $u,v$，另取固定远环带中的 $w$，使 $(w,u),(w,v)$ 均在 $\mathcal O$。由 $\rho$ 的三角不等式及 (3) 中固定倍率的可比性，
$$
 T_R(u,v)\le C\big(T_R(u,w)+T_R(v,w)\big).
$$
在三个环带上积分后取极限，得到 $T$ 在任意紧环带的平方上均为零。这与前面的非零性矛盾，证明 (4) 及 (2)。
