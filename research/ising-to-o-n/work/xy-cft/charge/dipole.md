# 读出内部向量的一个格点平移矩

**条件推导，待复核。** 取[单磁定标](magnetic.md)的前提。设 $X=(X_j^a)$ 支于 $Q_r$，空间为极向量，内部为标准实向量。置
$$
   g(n)=z(n)^2,\qquad h(n)=\tfrac12(g(n-1)-g(n+1)),\qquad
      l_n(X)=\frac{E[X_1^1 s^1_{ne_1}]}{h(n)}.
$$
以下 $n$ 足够大。由[磁点分离差商](../stress/visitor.md#混合分离核)有 $n h(n)/g(n)\to2\Delta$。置 $B_j=\nabla_j s_0$，这里 $\nabla$ 是格步一的中心差分。则 $l_n(B)=1$。

存在 $K,C,\eta>0$，对以上所有 $X$ 有唯一 $\lambda^\partial(X)$ 使
$$
 \boxed{\begin{aligned}
      |\lambda^\partial(X)|&\le C r m_r(X)/z(r),\\
      \left|l_n(X)-\lambda^\partial(X)\right|
                  +\frac{n\,m_n(X-\lambda^\partial(X)B)}{z(n)}
          &\le C(r/n)^\eta\,r m_r(X)/z(r),\qquad n\ge Kr .
 \end{aligned}}                                                      \tag{1}
$$
这里也可用任一方向轴上的对应分量。$m_r$ 取逐分量最大值。

## 基准与有限能级

由正边界一臂，$s_0$ 的单镜范数至多 $C z(r)$；中心差分先留一半正时间，再用正谱或[切向谱锥](../../ward/flux/cone.md)给 $C z(r)/r$。在[单镜到自由盒传递](../screen/crossbox.md#任意幂的传递)取指数四，用 $z$ 的正则变化，得到 $m_r(B)\le C z(r)/r$。差分的分离极限按 $n/z(n)$ 归一是 $\partial_j\Phi$。这也可只用[位置微分的点插入](../stress/tower.md)和上述预测界：任一聚点对全磁词的配对由差商确定，次数至多 $\Delta+1<2$ 的不可见部分由[四臂排除](../stress/closure.md#两次切口消去守恒向量)为零。

取 $\epsilon>0$ 充分小，$\Delta+1+2\epsilon<2$。按[径向升降与酉界](../stress/radial.md)及[最低磁层](../stress/fusion.md#只假定共形子列时)，在能量至多 $\Delta+1+2\epsilon$ 的可见空间中，这种空间和内部表示只有 $\partial_j\Phi$ 的一份。确实自旋非零的整数自旋初级能量至少二，标量初级须升一级，最低磁层之后有严格隙，由[有限能带](../stress/volume.md)即得。按[外测能带](../stress/energy.md#谱截断)及相同的四臂排除，这一结论在同样次数的全部原格插入空间也成立。

因此可用[单磁定标的倍增](magnetic.md#原格的倍增)，单位 $z(k)$ 换成 $z(k)/k$，基准换成 $B$，测量换成 $l_k$。具体在 $l_n(X)=0$ 时，设
$$
      N_n=\max_{r\le k\le n}(k/n)^\epsilon\, k m_k(X)/z(k).
$$
则 $n/r\to\infty$ 时 $\sup_{n\le k\le2n} (k m_k(X)/z(k)+|l_k(X)|)=o(N_n)$。反例除以 $z(n)N_n/n$ 后有 $\Delta+1+\epsilon$ 次界，刚得的唯一极限又被 $l_n$ 消去，矛盾。对 $X-l_n(X)B$ 用这一式，$N_{2n}$ 收缩系数至多 $2^{-\epsilon}+o(1)$，倍间 $l_k$ 的改变量可和，即 (1)。

## 不要求读数有空间对称性

对任意只具内部向量型的 $H$，定义
$$
      L_j(H)=\lim_{n\to\infty}
            \frac{E[H^1(s^1_{ne_j}-s^1_{-ne_j})]}{2h(n)} .
$$
令 $\mathcal G$ 为实际立方群，对每个 $k$ 定义
$$
   X_k=\frac{1}{\#\{g:g e_j=\pm e_k\}}
             \sum_{g:g e_j=\pm e_k} (e_k\cdot g e_j)\,gH.
$$
这是极向量，且 $l_n(X)$ 正是极限号下的比值。因此极限存在，并享有 (1) 的第一行及比值误差。若 $\tau_x$ 将支撑平移 $x$，则
$$
 \boxed{\quad
       \lambda(\tau_x H)=\lambda(H),\qquad
       L_j(\tau_x H)=L_j(H)+x_j\lambda(H).
 \quad}                                                             \tag{2}
$$
这里 $H,x$ 在取远端极限时固定。第一式由[单磁定标](magnetic.md)及固定平移下的单位比较得到。第二式中先将 $H$ 换成 $H-\lambda(H)s_0$。此差有 $m_n=O_H(z(n)n^{-\eta})$，故平移远腿有界格数所改的相关至多 $C_{H,x}g(n)n^{-1-\eta}$。具体以该轴为时间，在两端各取 $n/4$ 处预测的反射向量，范数分别至多 $C_H z(n)n^{-\eta}$ 及 $C z(n)$，中间保留正比例热时间，由正传播与谱锥对法向及切向移动均付 $C_x/n$。对基准 $s_0$ 则由二点一次差商及 $n h(n)/g(n)\to2\Delta$ 直接得到 $x_j$，证毕。
