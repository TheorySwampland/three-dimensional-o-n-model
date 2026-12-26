# 带面内见证的角响应向任意正时间段传播

**条件定理，研究推导待复核。** 取[平面磁窗的平方响应](angular.md)中同一组好尺度 $L$、窗及 $G,\phi$。任取 $0<a<b<\infty$，$(a,b)$ 内的间隙不要求靠近零。有常数 $C,\lambda>0$ 使 $0<u<1$ 时
$$
    \boxed{\quad
      \big|\{t\in[a,b]:
             |E[G D_\phi R_{\lfloor tL\rfloor}]|\le u\}\big|
                       \le C(u+L^{-1/2})^\lambda .
          \quad}                                                    \tag{1}
$$
左边为实参数的 Lebesgue 长度。在[多个时间的乘积](angular.md#多个时间的乘积)版本中，同式适用于按一个共同的 $t$ 把每一段正时间间隙设为 $\lfloor t d_i L\rfloor$，$d_i>0$ 任取固定值。常数对这些 $d_i$ 在紧正区间内一致。特别地，在任一固定正时间段中可选占比任意接近一的一组间隙，使[逐次带噪读数下界 (4)](angular.md#可逐次选行的下界)只损失固定倍数。没有要求原格磁场成立高阶伸缩律。

## 复时间的四阶控制

写 $\pi$ 为整层真实律，$P$ 为正的平稳可逆转移。用
$$
                    H_z=e^{z(P-1)} .
$$
在 $|\operatorname{Im}z|<c\operatorname{Re}z$ 内有 $\|H_z\|_{4\to4}\le1$，也可取指数 $8$，$c$ 为共同的充分小绝对常数。确实对 $q=4,8$，$a,b\in\mathbb C$，设
$$
        W=(\bar a |a|^{q-2}-\bar b |b|^{q-2})(a-b).
$$
则 $\operatorname{Re} W\ge0$，$|\operatorname{Im}W|\le(q-1)\operatorname{Re}W$。沿 $a,b$ 间线段积分实二维映射 $x\mapsto |x|^{q-2}x$ 的导数即可，其特征值介于 $|x|^{q-2}$ 和 $(q-1)|x|^{q-2}$。对 $\|H_{s z}f\|_q^q$ 在实 $s\ge0$ 微分，由可逆性将结果写成 $-q E\operatorname{Re}(z W)/2$，其中 $a,b$ 为相邻整层的函数值。故该导数非正。

二阶上 $H_z$ 是收缩且与 $P$ 交换。因此
$$
        \mathcal N_j(H_z f)\le\mathcal N_j(f),\qquad
   \mathcal N_j(f)^2=E|f(X_j)-f(X_0)|^2
                         =2\langle f,(1-P^j)f\rangle .
$$
对实整数 $n\ge1$ 则 $\|H_n-P^n\|_{2\to2}\le C/n$，由谱点 $0\le p\le1$ 上 $|e^{-n(1-p)}-p^n|\le C/n$。同样 $|s-n|\le1$、实 $s\ge 2$ 时有 $\|H_s-P^n\|\le C/s$。

## 角响应的正规族

设 $F_i=h_i(U)$ 为各枚固定平面读数。按时间顺序用
$$
  \mathcal R_L(z_1,\ldots,z_n)
      =H_{Lz_1} M_{F_1} H_{Lz_2}M_{F_2}
                           \cdots H_{Lz_n} F_n
$$
表示传播与乘法的交替，$M$ 次数为 $n-1$。单时间时就是 $H_{Lz_1}F_1$。取
$$
    f_L(z)=-E[(D_\phi G+S G)\mathcal R_L(z)],
$$
$S$ 为[真实转角得分](angular.md#得分分尺度配对)。在上述复扇区的乘积域，$f_L$ 全纯且一致有界。

事实上，$\|\mathcal R_L\|_4\le1$。对任意原格乘子 $|A|\le1$，$\|B\|_4\le1$，
$$
       \mathcal N_j(A B)\le\mathcal N_j(B)
                          +\|A(X_j)-A(X_0)\|_4 .
$$
由[单窗差分](../../ward/density.md#单层接触)及有界性，每个 $F_i$ 和 $G$ 的四阶差分范数至多 $C(j/L)^{1/16}$，$1\le j\le L$。所以
$$
                   \mathcal N_j(G\mathcal R_L)
                                    \le C_n(j/L)^{1/16}.
$$
按[得分的尺度分解](angular.md#得分分尺度配对)，在各个 $j$ 只须再乘 $(L/j)^{1/32}$，而第一项是 $O(\sqrt{\log(2L)} L^{-1/16})$，给出可求和的界。另一个乘子 $D_\phi G$ 的二阶范数有界。这一步不必控制复杂时间下的条件均值上确界。

在正实参数的紧子集上，用原格步数 $\lfloor z_i L\rfloor$ 计算的 $E[G D_\phi R]$ 与 $f_L(z)$ 之差为 $O(\sqrt{\log(2L)}/L)$，只须由分部积分、$\|S\|_2=O(\sqrt{\log(2L)})$ 和上节算子逼近作望远镜求和。因此对 $g_L(z)=f_L(d_1 z,\ldots,d_n z)$，任意极限全纯函数都不是恒零。实际上按[短时间下界 (1)](angular.md#任意非恒定光滑平面磁窗的有隙预测需要正幂个报告)，取足够小的固定实数 $z_0>0$ 后有 $g_L(z_0)\ge c_0>0$。

## 实轴上的小值集

存在整数 $k$ 和 $\epsilon>0$，使
$$
          \max_{0\le j\le k}|g_L^{(j)}(t)|\ge \epsilon
                              \qquad(t\in[a,b]).
$$
否则可取各阶导数依次趋零的点列。由局部有界全纯族的紧性，沿共同子列这些点收敛，函数及各阶导数在邻域紧集上一致收敛。极限有一点所有阶导数为零，与 $g_L(z_0)$ 的下界矛盾。

各个 $g_L$ 在实轴为实值，且到 $k+1$ 阶的导数有一致上界。将 $[a,b]$ 分成固定个数的充分短区间，每段都有一个 $0\le j\le k$ 使 $|g_L^{(j)}|\ge\epsilon/2$。$j=0$ 时小阈值下无贡献。$j\ge1$ 时，若该段上 $|g_L|\le v$ 的集合长度为 $l>0$，可在其中取 $j+1$ 个相距至少 $l/(3j)$ 的点。插值差商及中值定理给 $\epsilon/2\le C_j v l^{-j}$。故总长度至多 $C v^{1/\max(1,k)}$。取 $v=u+C\sqrt{\log(2L)}/L$，即得 (1)。
