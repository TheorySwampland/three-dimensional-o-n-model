# 真首达后的可见右点与法向导数

**研究推导，待复核。** 用[排除横向偏移](excursion.md#结论)的三维零场最近邻单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点及该温度的周期极限。假设 W，取 $3/2<\rho<2$ 宽二荷纪录的共同子列。以下在**原来的尺度列**上处理任意 Yukawa 混合，不把尺度再换成牛顿平台。

## 结论

令 $S=\{x_1=0\}$，$\theta$ 为过 $S$ 的反射。$w$ 为开负侧非负非零光滑紧支起窗。取实际普通桥在首次到达 $S$ 的入步报告、停时 $\sigma$、首达位置 $Y$、可见轨迹 $X$ 和时长 $T$ 的任一共同极限。写 $z=X_\sigma$。按[未归一的可见续路 (1)](../duplicate/visible.md#结论)，在 $\sigma<T$ 上给定报告和 $z$ 后，终窗 $h$ 的质量是 $p_h(z)=G*h(z)$ 乘与 $h$ 无关的测度 $d\Lambda$。设 $\lambda$ 为 $\Lambda$ 在 $z$ 上的边缘，$\lambda_S$ 为 $\lambda$ 在 $S$ 上的限制，认作二维测度。

用
$$
    G(x)=\int_{[0,\infty)}
             \frac{e^{-\sqrt t|x|}}{4\pi |x|}\,\mu(dt),\qquad
    M=\mu([0,\infty)),\qquad
    Z(d)=\int_{|v|<d}G(0,v)\,dv .
$$
则若 $M<\infty$，
$$
     \boxed{\quad
         M\,d\lambda_S(v)\ \ge\ -2\partial_1 p_w(0,v)\,dv ,
         \qquad z=Y\quad\Lambda\text{ 几乎处处于 }\{z\in S\}.
         \quad}                                                     \tag{1}
$$
右侧密度在整个面上严格正。即使 $M=\infty$，对面上任意非负光滑紧支函数 $\chi$ 仍有
$$
    \boxed{\quad
      \liminf_{d\downarrow0}\frac{Z(d)}{d}
              \int_{|z_1|\le d}\chi(z')\,d\lambda(z)
             \ \ge\ c\int \chi(v)(-\partial_1p_w)(0,v)\,dv .
       \quad}                                                       \tag{2}
$$
(2) 只测可见右点到面的距离，没有将其横坐标换成 $Y$。

## 两侧的势

固定一个支在开正侧的基准终窗 $g$，非负非零，光滑紧支。报告同时保留真首达位置。因 $\int p_g\,d\lambda\le G(w,g)$，$\lambda$ 局部有限。可用可数稠密的终窗表取共同聚点。格上先取充分大偶周期，绕到周期对面以及真实步列出定标大盒的质量用[六张真面的比较](../../continuity/real-wick.md#反射图和二阶球谐)消去。对支在开正侧的任意非负光滑紧支终窗 $h$，真实格步必须先到 $S$，极限中 $\sigma<T$，因为 $X_{T-}=X_T$ 在开正侧。于是
$$
                 \int p_h\,d\lambda=G(w,h).
$$
对开负侧的同类终窗，则
$$
                 \int p_h\,d\lambda\le G(w,\theta h)
$$
由[同侧触面反射 (6)](../../continuity/real-wick.md#反射图和二阶球谐)。此处只用包含关系，即使有成功而续路为空的部分也不必计入左侧。故以分布序有
$$
          F=p_w-G*\lambda,\qquad
          F=0\ (x_1>0),\qquad
          F\ge p_w-p_w\circ\theta\ (x_1<0).
                                                                    \tag{3}
$$
由于 $p_h$ 对紧支上的一致逼近连续，以上关系由可数表即得。

## 横向平滑再作法向二差

记 $\kappa=\sqrt t$，
$$
       K_\kappa(s,u)=\int_{\mathbb R^2}
              \chi(v)\frac{e^{-\kappa\sqrt{s^2+|u-v|^2}}}
                             {4\pi\sqrt{s^2+|u-v|^2}}\,dv .
$$
有 $|K_\kappa|\lesssim_\chi(1+\kappa)^{-1}$，横向作用固定阶导数也一样。由[面内可积性](../frame/face.md#两端都在面上时的对照)，
$$
       Z(d)=\frac12\int\frac{1-e^{-\kappa d}}{\kappa}\,\mu(dt)
                 \asymp \int\min(d,1/\kappa)\,\mu(dt)<\infty ,
                                                                    \tag{4}
$$
零质量按连续延拓。故在 $z$ 的固定紧区对 $\lambda$ 积分时，$G*\lambda$ 与 $\chi$ 的横向配对是法向的连续函数。

远处同样如此。具体对 $x$ 取固定紧集，$|z|$ 足够大时，
$$
        |\partial_1^j G(x-z)|\le C p_g(z),\qquad 0\le j\le2 .
$$
取有限 $B$ 使 $0<\mu\{\kappa\le B\}<\infty$。对 $\kappa\le B+1$ 用同一份质量的核比较，两个有界端点到 $z$ 的距离只差常数。余下的质量用 $e^{-(B+1)(|z|-C)}$ 及 (4) 控制，导数多出的固定幂由指数吸收，再与 $\kappa\le B$ 部分的下界比较。因此先固定一座足够大的紧盒，盒外部分的法向二差除以 $d$ 为 $O(d)$。

写 $F_\chi(s)=\int\chi(v)F(s,v)\,dv$，取上述连续版本。用 (3) 得
$$
       \liminf_{d\downarrow0}
            \frac{F_\chi(-d)+F_\chi(d)-2F_\chi(0)}{d}
                \ge -2\int \chi(v)\partial_1 p_w(0,v)\,dv .          \tag{5}
$$
$p_w$ 在面附近光滑，法向导数严格负。分子内 $p_w$ 自身的二差只付 $O(d^2)$。

先取 $M<\infty$。在 $s\ne0$，$|\partial_s K_\kappa|\le\|\chi\|_\infty/2$，只须先对核的同号导数作整面绝对积分。两侧导数在零处之差为 $-\chi(u)$，也可由
$$
             \partial_s^2 K_\kappa
               =(\kappa^2-\Delta_u)K_\kappa-\chi(u)\delta_0(s)
                                                                    \tag{6}
$$
读出。因此对 $K_\kappa(s-z_1,z')$ 在 $s=0$ 取二差除以 $d$，逐点极限为 $-\chi(z')\mathbf1_{\{z_1=0\}}$，且在上述紧盒可用有界收敛。代入 (5) 得 (1) 的测度不等式。位置相等由[连续触面的横向偏移为零](excursion.md#结论)给出。

## 谱总质量不受限时

对 $\kappa d\le1$，用 (6) 对核的**负**二差除以 $d$ 作上界。舍去 $-\kappa^2 K_\kappa$，其余至多为
$$
        \chi(z')\mathbf1_{\{|z_1|\le d\}}+ C_\chi d/(1+\kappa).
$$
对 $\kappa d>1$ 且 $|z_1|>d$，仍用 (6)，没有第一项。对 $\kappa d>1$ 且 $|z_1|\le d$，可改用两倍中心值除以 $d$，至多为
$$
             \frac{\chi(z')}{d\kappa}+\frac{C_\chi}{d\kappa^2}.
$$
确实将积分中的 $\chi(v)$ 上控为 $\chi(z')+C_\chi|z'-v|$ 后在零法向距离积分即可。最后的误差对 $\kappa>1/d$ 积掉至多为 $C_\chi\int_{\kappa>1/d}\kappa^{-1}\mu(dt)=o(1)$。其余误差在固定紧盒也是 $o(1)$，盒外已由 $p_g$ 处理。用 (4) 合并主项再用 (5) 即证 (2)。
