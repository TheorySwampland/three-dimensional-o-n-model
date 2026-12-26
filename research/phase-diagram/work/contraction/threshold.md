# 盒和、定荷增压与相邻温度的实际质量

研究推导，待复核。三维最近邻铁磁单位球面，固定有限 $N\ge3$，$\beta\in\mathcal D_N$，$m_*=0$。写 $G$ 为严格零场偶周期立方盒极限的点积二点，$X_R=\sum_{|x|_\infty\le R} G(x)$，$g$ 为单平面化学势体增压。以下不要求发散集为区间。

## 同一半径

每个充分大的 $R$ 上有
$$
       \boxed{\qquad X_R\,g(1/R)^{3/8}\ge c .\qquad}                 \tag{1}
$$
因此若 $g(\mu)\lesssim |\mu|^q$ 在零附近成立，则 $X_R\gtrsim R^{3q/8}$。特别地，若 $g(\mu)\lesssim_\epsilon |\mu|^{3-\epsilon}$ 对每个 $\epsilon>0$ 成立，就有 $\liminf\log_R X_R\ge9/8$。这样的化学势上界目前尚未证明。

证明只用[局部虚角比较](lipschitz.md)导出的[实场分割](../neutrality/divide.md)和[实场弱幂 (1)](../disorder/average.md)。令 $b=g(1/R)$，这是趋零的正数，见[棋盘下界](../neutrality/tile.md)及[定荷能的体极限](../../../ising-to-o-n/work/continuity/density-energy.md#一扇区和横截面的拼接)。取 $h>0$ 使 $hM(h)=b$，$\chi=M(h)/h$。实场分割给 $\chi\lesssim X_R$，弱幂给 $\chi\gtrsim h^{-6/11}$。故
$$
                   b=h^2\chi\gtrsim\chi^{-8/3}
                                    \gtrsim X_R^{-8/3}.
$$
这在全部分量去掉了[另一路两窗递推](recursion.md#同一个化学势下用全部距离的两窗)的双对数损失。更一般地，只要有 $M(h)\gtrsim h^a$，$0<a<1$，(1) 的 $3/8$ 就可换成 $(1-a)/(1+a)$。

## 跨温度

取 $x=\log\beta$，令 $p(x)$ 为零场每点压强，$B_x(t)=p(x+t)+p(x-t)-2p(x)$。在 $x+t$ 处记 $\tau$ 为零场单轴二点的指数质量。则 $t$ 足够小且 $\tau>0$ 时，
$$
           \boxed{\qquad
           X_{2/\tau}\,B_x(t)^{3/8}\ge c .
                \qquad}                                           \tag{2}
$$
盒和仍在 $x$ 上。确实，由[对数逆温度中点 (2)](../neutrality/interval.md#温度和化学势一起取中点)，$\tau\to0$ 且 $2g(\tau/2)\le B_x(t)$，应用 (1) 即得。

例如沿 $\tau\downarrow0$ 的任一列，若在对应半径有 $X_{2/\tau}\le C\tau^{-q}$，且 $B_x(t)\le C'|t|^2$，则 $\tau\lesssim |t|^{3/(4q)}$。在 $q\le9/8$ 时比[原有的跨温度质量界](../neutrality/interval.md#温度和化学势一起取中点)去掉对数，$q<9/8$ 时还改进幂次。这里没有假设相邻温度在发散点的哪一侧。

同一温度下，若另加垂直于化学势平面的实场 $u$，以 $\tau(u)$ 记平面内横向二点的指数质量，则
$$
                 X_{1/\tau(u)}[uM(u)]^{3/8}\ge c .
$$
由[正交实场的零增压区](../neutrality/interval.md#垂直实场)有 $g(\tau(u))\le uM(u)$ 且 $\tau(u)\to0$，故直接用 (1) 即可。不将指数质量的倒数等同于二阶矩长度。
