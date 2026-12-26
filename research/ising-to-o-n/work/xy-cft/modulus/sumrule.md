# 实边的角能量和零半径漏失有同一条总和公式

**研究推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$ 满足 [W](../normalization.md)。用[外楔交的解析嵌入](../atlas/causal.md)、[质量方程](../atlas/pencil.md)及[外整锥的联合谱律](../atlas/spectrum.md)。令
$$
       \delta(t)=1-\|u(t)\|^2,\qquad b_o(t)=1-\|u(t+i)\|^2,\qquad
       \nu=3/2-\Delta .
$$
$C$ 仍表闭算子笔的常数形式。这里 $b_o$ 为标量缺失，和一次项 $B/2$ 区分。用 $\eta$ 表外楔交极限在标准部分的联合谱律，规定
$$
       \gamma_o=
        \begin{cases}
         2\pi\displaystyle\int\lambda\,d\eta(\sigma,\lambda)
                                               &\eta(1)=1,\\
         +\infty &\eta(1)<1 .
        \end{cases}
$$
有限轴的负部可积由详细平衡得到。$\gamma_o$ 允许为无穷，不将它换成内部整锥的 $\gamma$。

## 结论

有扩展非负实数的等式
$$
     \boxed{\qquad
        \int_{\mathbb R}\left(\frac{C[u(t)]}{1+t^2}+\delta(t)\right)dt
                 =\pi\nu^2\|u(i)\|^2+\frac{2\gamma_o}{\pi}.
             \qquad}                                             \tag{1}
$$
特别地，若左侧有限，则外标准部分占满一次空间，模偏移的绝对一阶矩有限。反过来这两个结论一起也保证左侧有限。此时
$$
       \lim_{T\to\infty}\int_T^{2T}
             \left(\frac{C[u(t)]}{t}+t\delta(t)\right)
                                    \frac{dt}{t}=0.                \tag{2}
$$
无需预先排除零半径。若 $C[u(t)]$ 只知[一般实边上界](../atlas/pencil.md#实边值和图范数) $O(1+t^2)$，(1) 的有限性尚未得到。

## 一个实边和一个内点

在实边范数 Lebesgue 点写 $q=t+i,\ d=q^2+\nu^2$。由弱虚移取第二槽 $u(t)$ 与同一向量配对，除以 $q$ 再取虚部即可消去 $B[u(t)]$。得
$$
         C[u(t)]=(t^2+1)\|u(t)\|^2
               -\Re\left[-i(t-i)d\langle u(t),u(t+2i)\rangle\right].
                                                                    \tag{3}
$$
取 $1<a<b$ 及
$$
               f(z)=\frac1{z^2+a^2}-\frac1{z^2+b^2}.
$$
(3) 中减去把 $u$ 换成同一固定单位向量时右边的值 $\nu^2$，再乘 $f(t)$ 积分。右边的配对差在 $-2<\Im z<0$ 上为有界全纯函数
$$
                 1-\langle u(\bar z),u(z+2i)\rangle .
$$
因此可把积分路径从 $z=t$ 移至 $z=x-i$。具体先从 $\Im z=-\epsilon$ 出发，实边用有界性及范数边值收敛。乘子 $-i(z-i)((z+i)^2+\nu^2) f(z)$ 单独看来仅 $O(1/|z|)$，所以先取 $|\Re z|\le L$ 的矩形，两侧竖段的积分为 $O(1/L)$。在原实边取实部后由 (3) 的二次上界绝对可积。在新路径配对差等于实数 $b_o(x)$，而
$$
  \Re\frac{-i(x-2i)}{(x-i)^2+a^2}
            =\frac{-2(a^2-1)}
                   {(x^2+(a-1)^2)(x^2+(a+1)^2)} .
$$
故取实部后也绝对可积，无须分别对两项三次乘子作无界积分。设
$$
     J(a)=2(a^2-1)\int_{\mathbb R}
          \frac{(x^2+\nu^2)b_o(x)}
             {(x^2+(a-1)^2)(x^2+(a+1)^2)}\,dx .
$$
得到任意 $1<a<b$ 的有限等式
$$
     \int f(t)\big(C[u(t)]+(1+t^2)\delta(t)\big)\,dt
             =\pi\nu^2(1/a-1/b)+J(b)-J(a).                          \tag{4}
$$
于是 $J(a)-\pi\nu^2/a$ 随 $a$ 递增。令 $a\downarrow1$，由 $b_o$ 连续有界及 Poisson 逼近恒等核，
$$
                 J(a)\longrightarrow\pi\nu^2 b_o(0).
$$
确实提出 $(a-1)/(x^2+(a-1)^2)$ 后，剩余的因子 $2(a+1)(x^2+\nu^2)/(x^2+(a+1)^2)$ 一致有界且在原点趋于 $\nu^2$。由单调收敛，(1) 左边因此为 $\pi\nu^2\|u(i)\|^2+\lim_{b\to\infty}J(b)$。

## 整锥图差识别剩余常数

对任意 $0<c<d<\infty$，有
$$
          \lim_{L\to\infty}\int_{c L}^{d L}b_o(t)\,dt
                       =\frac{\gamma_o}{\pi}\log(d/c).             \tag{5}
$$
说明这里采用[内部截锥的 Mellin 证明](../coboundary/mellin.md#将截面向过去送)时需要替换的前提。

* 外楔交 $N_{L,0}=T_u(-L)\mathcal A_{y^2/L}T_u(L)$ 递增至 $N_0$，且包含对应一次截锥的实空间，由[光面极限](../atlas/detector.md#递增性与退化部)及实际内区包含。
* 外模平移与一次的差为质量导数上的 $b_o$ 乘子。由[解析嵌入 (6)](../atlas/causal.md#质量差与零半径)及其后质量导数的反号酉变换即得，$b_o$ 为偶。因此该 Mellin 证明的 (2) 对外部同样成立。
* 外整锥的图正差压在一次空间是 $\gamma_o$ 乘恒等。由[联合律 (2)](../atlas/spectrum.md#两个切面的归一)取形状测试为一及[图正差积分 (4)](../atlas/lower.md#整锥图差就是偏移的一阶矩)，逐点积分的证明只用模偏移与物理伸缩的联合压缩为乘积，及标准部分之外图第一槽为恒等。无需假定 $N_0$ 保持改变无穷方向的 Lorentz 变换。
* 有了递增性与一次实空间的包含，原证明的两次单调收敛适用。被减去的起始一次截锥和一次整锥均未变化。余下的一维驻相及区间逼近原样给出 (5)。

现在用 $x=bs$，则 $J(b)$ 等于 $b\,b_o(bs)ds$ 按偶权
$$
          \frac{2(1-b^{-2})(s^2+\nu^2/b^2)}
                       {(s^2+(1-1/b)^2)(s^2+(1+1/b)^2)}
$$
的积分。该权在正紧段上一致趋于 $2s^2/(1+s^2)^2$，故 $\gamma_o=\infty$ 时由 (5) 得 $J(b)\to\infty$。若 $\gamma_o$ 有限，按 (5)，$b\,b_o(bs)ds$ 在每个正二倍区间的总质量有统一上界，区间对应原变量有界时还可用 $b_o\le1$。当 $b\ge2$ 时，$s^2$ 项的上界为 $C\min(s^2,s^{-2})$，其两端可按二倍段求和，余下 $\nu^2/b^2$ 项用 $b_o\le1$ 积分只付 $O(1/b)$。于是
$$
         \lim_{b\to\infty}J(b)
            =\frac{2\gamma_o}{\pi}\int_0^\infty
                    \frac{2s^2}{(1+s^2)^2}\frac{ds}s
            =\frac{2\gamma_o}{\pi}.
$$
这就证明了 (1)。特别 $J(b)$ 的极限只需外图差，不需要内外整锥相同。
