# 固定格点拉普拉斯特征值时的方向比较

**研究推导，待复核。** 与[两个面对角反射](mirror.md)一样，$S$ 是支在第三轴上的有界实局部函数的平移自配对谱密度，包括单点自旋。用对称性，记前两个频率变量为
$$
            x=2-2\cos k_1,\qquad y=2-2\cos k_2,
                \qquad x,y\in[0,4].
$$
固定第三频率 $\tau$。以下先取 $\tau\ne0\bmod 2\pi$，去掉这个条件时，只在总动量非零处使用。

## 结论

固定 $x+y=s\in(0,4]$。存在有限正测度 $\lambda_{s,\tau}$ 于 $[0,4/s^2]$，使
$$
    \boxed{\qquad
       S(x,y,\tau)= S(s,0,\tau)+
                \int\frac{xy}{1-a xy}\,d\lambda_{s,\tau}(a).
     \qquad}                                                      \tag{1}
$$
在 $xy=s^2/4$ 取不减极限。对于 $4<s<8$，把 $xy$ 改为 $(4-x)(4-y)$，首项改为 $S(4,s-4,\tau)$，测度的支撑改用 $8-s$。$s=8$ 只有一个点。

特别地，保持 $s$ 时 **$S$ 随 $xy$ 不减**，原点以外的谱密度在两坐标尽量不等时最小，在二者相等时最大。区间内部作为 $xy$ 的函数，各阶导数非负。对点积二点的谱密度，在固定 $\sum_{i=1}^3 x_i$ 的截面，最大值在三个 $x_i$ 全相等处，最小值在至多一个 $x_i$ 属于 $(0,4)$ 的地方。这由逐对平均或将一对推到端点即得。对支在第三轴上的角流 $j_3$，相应的 $\widehat K_{33}=d_0-S$ 则反向。此处比较的是格点拉普拉斯的等值面，与固定欧氏频率半径不同。

## 缩放两个对角余弦

先取 $s<4$，令 $\rho=\sqrt{1-s/4}\in(0,1)$。以
$$
      u=\cos((k_1+k_2)/2),\qquad v=\cos((k_1-k_2)/2)
$$
写 $S$ 为 $\mathcal S(u,v)$，有
$$
       x+y=4(1-uv),\qquad xy=4(u-v)^2 .
$$
把[双曲角与条带](mirror.md#双曲角与条带)中的函数改成
$$
            H(z,w)=\mathcal S(\rho\tanh z,\rho\tanh w).
$$
对固定实 $w$，仍可用原来的实角切片，只在 (3) 中把 $\tanh z$ 换成 $\rho\tanh z$，测度取横余弦为 $\rho\tanh w$ 的条件测度。一致总量界、联合全纯域、两种对称及负谱部分的估计都不变。此时 $H(+\infty,+\infty)=\mathcal S(\rho,\rho)=S(s,0,\tau)$。

取 $\pi/4\le L<\pi/2,\ h=L/2$，写
$$
           F_L(z)=H(z+\mathrm i h,z-\mathrm i h),
             \qquad b_L(t)=\operatorname{Im}F_L(t+\mathrm i h).
$$
对 $X\ge0$，将[Poisson 导数式 (6)](mirror.md#双曲角与条带)从 $X$ 积到无穷，得
$$
 \begin{aligned}
      S(s,0,\tau)-F_L(X)
           &=\int_0^\infty Q_h(X,t)b_L(t)\,dt,\\
      Q_h(X,t)&=\frac1h
           \frac{\sinh(\pi t/h)}{\cosh(\pi X/h)+\cosh(\pi t/h)} .
 \end{aligned}                                                     \tag{2}
$$
在固定 $L$ 时，由实角切片公式及 $\operatorname{Im}\tanh(t+\mathrm i L)=O_L(e^{-2t})$，右侧绝对可积。又
$Q_h(X,t)\le Q_h(0,t)\lesssim\min(1,t)$，故 $b_L$ 的负部由同页 (5) 知在 $L\uparrow\pi/2$ 时贡献趋零。

左侧在此极限收敛。理由是 $\rho\tanh(X\pm\mathrm i\pi/4)$ 的模为 $\rho<1$，而 $\mathcal S(u,v)$ 在 $|u|,|v|<1$ 联合全纯，这也可对未缩放的双曲角用[全纯域 (4)](mirror.md#双曲角与条带)。两种延拓由实区间一致而在沿途相同。因此，取 $X=0$，正测度
$$
                    Q_h(0,t)(b_L(t))_+\,dt
$$
质量一致有界。取一列在 $[0,\infty]$ 上弱收敛至 $\zeta$。这个极限支在 $0\le t\le\operatorname{artanh}\rho$。事实上，在 $t\ge\operatorname{artanh}\rho+\delta$ 上，$|\rho\tanh(t+\mathrm i L)|\le\rho\coth t\le1-c_{\rho,\delta}$，因而实角切片分母一致离零，$b_L(t)$ 在那里至多 $C_{\rho,\delta,\tau}(\pi/2-L)e^{-2t}$。

## 从负乘积回到正乘积

(2) 中的归一核 $Q_h(X,t)/Q_h(0,t)$ 在两端按连续值取，随 $h\uparrow\pi/4$ 一致趋于
$$
       \frac{1+\cosh(4t)}{\cosh(4X)+\cosh(4t)}
          =\frac{\cosh^2(2t)}{\cosh^2(2X)+\sinh^2(2t)} .
$$
另一方面，$u,v=\rho\tanh(X\pm\mathrm i\pi/4)$ 时 $uv=\rho^2$ 且
$$
                    xy=-\frac{16\rho^2}{\cosh^2(2X)}=-w .
$$
因此对 $0<w<16\rho^2$，延拓后的 $S(s,0,\tau)-S(x,y,\tau)$ 等于
$$
         \int\frac{w}{1+a w}\,d\lambda_{s,\tau}(a),
        \quad a=\frac{\sinh^2(2t)}{16\rho^2},\qquad
         d\lambda_{s,\tau}
         \ \text{为}\
         \frac{\cosh^2(2t)}{16\rho^2}\,d\zeta(t)\ \text{的推前}.
$$
由 $t\le\operatorname{artanh}\rho$ 得 $a\le 1/[4(1-\rho^2)^2]=4/s^2$。

固定 $uv=\rho^2$，写 $u=\rho e^z,v=\rho e^{-z}$。两边在 $z=0$ 附近全纯，且 $xy=16\rho^2\sinh^2 z$。已在一小段虚轴相等，故可以延至实 $z$ 使 $|z|<\log(1/\rho)$，沿途两余弦在单位圆内，积分分母也不为零。这给出全部 $0\le xy<s^2/4$ 的 (1)，端点由连续性。这里没有把真实谱积分取到一条未经证明的切口之上。

## 其余端点

$s=4$ 时可用 $u=0$，$xy=4v^2$。此时 $\mathcal S(0,v)$ 偶，将原来的对角谱核对 $v,-v$ 平均即可把 $v$ 依赖写为
$$
             \frac{1-r^2}{1+r^2}\,
               \frac1{1-\big(2r/(1+r^2)\big)^2 v^2},
$$
减去 $v=0$ 的值即得所需支撑。$s>4$ 时把两格频率同时平移 $\pi$，即 $(x,y)\mapsto(4-x,4-y)$。这只使一个对角余弦反号，转移谱参数可改成 $-r$，并仍有交换及同时反号对称，故前面的证明适用。

最后当 $\tau\to0$ 时，固定 $0<s<8$ 的切片上一致连续。用 (1) 在乘积区间中点的值控制测度总量，取弱极限，先给出内点公式，再由连续性得到端点。

## 小频率的相对误差

还可以收紧 (1) 的测度支撑。写 $z=2-2\cos\tau$。在 $0<s<4$ 有
$$
          \operatorname{supp}\lambda_{s,\tau}
                   \subseteq [0,1/(4(s+z))].                         \tag{3}
$$
因此当 $xy<4(s+z)$ 时，实际谱密度满足
$$
 \boxed{\quad
  0\le S(x,y,\tau)-S(s,0,\tau)
  \le \frac{xy\left(\frac1{4(s+z)}+\frac1{4(4-s)}\right)}
            {1-xy/(4(s+z))}
          \big[S(s,0,\tau)-S(4,0,\tau)\big].
 \quad}                                                            \tag{4}
$$
特别 $s\le1$ 时系数是 $O(xy/(s+z))$，对任意上述局部读数均无须先假设其自配对的幂型。这里及 (1) 对多个实读数的对称双线性型也有半正定意义的比较，实线性组合再作自配对即可。

证明 (3) 时先取 $z>0$。在 $0<t<\operatorname{artanh}\rho$ 上，(2) 的边界参数趋向
$$
              u=\rho\coth t>1,\qquad v=\rho\tanh t<1 .
$$
[格点能量证明的第二次延拓](../erosion/cone.md#三次延拓)给出 $u+v<\sqrt{4+z}$ 时，$\mathcal S(u,v)$ 延拓穿过实轴，且为实值。该页的条件 $|x-4|=|y-4|=2(u+v)$ 正适用于此。因而在满足这个严格不等式的开集上 $\zeta$ 没有质量，局部紧区间上可用全纯延拓的一致有界性。这也排除了 $t=\operatorname{artanh}\rho$ 的端点，在该处 $u=1$，且 $1+v<2$。故
$$
           a=\frac1{4(u-v)^2}
                \le\frac1{4(4+z-4\rho^2)}
                =\frac1{4(s+z)}
$$
在支撑上成立，$t=0$ 按 $a=0$ 处理。送 $z\downarrow0$ 时沿用前一节的弱极限。

取上文负乘积 $w=16\rho^2=4(4-s)$，即 $x=s-4,y=4$。此处 $\mathcal S(u,v)$ 的值恰为原坐标谱延拓 $S(s-4,4,\tau)$，因为从 $x=0,y=s$ 沿 $x+y=s$ 移到该处时，始终 $-x<y$，两个延拓在起点附近及沿途一致。由原坐标转移谱的单调性，
$$
       S(s,0,\tau)-S(4,0,\tau)
           \ge S(s,0,\tau)-S(s-4,4,\tau)
           =\int\frac{4(4-s)}{1+4(4-s)a}\,d\lambda_{s,\tau}.
$$
逐点比较这个核和 (1) 的核，代入 (3)，即得 (4)。
