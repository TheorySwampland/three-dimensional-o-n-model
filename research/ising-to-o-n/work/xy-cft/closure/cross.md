# 两个端分别从纵向转到横向的混合差

**有限图推导，待复核。** 在[第三象限的零点](quadrant.md)中以角度 $\alpha,\beta$ 分别标记 $u,v$ 两组场。$w$ 总取 $X+$。记配分函数为 $Z_{\alpha\beta}$，下标 $0,+,-$ 表 $0,\pi/2,-\pi/2$。若撤去某组场，在相应下标用 $\varnothing$。下文 $u,v,w$ 都是非负的强度，可以相交。记
$$
           T=u^{\mathsf T}K_{w+u+v}v,\qquad
           L=\log\frac{ Z_{++} Z_{00} }{ Z_{+0} Z_{0+} } .
$$

## 纵横交换的四个角

有
$$
 \boxed{\quad
  0\le L\le \log\frac{Z_{++}}{Z_{+-}},\qquad
      T<1/4\quad\Longrightarrow\quad
              L\le 2\operatorname{arctanh}(4T) .
       \quad}                                                       \tag{1}
$$
因此当 $T\le1/8$ 时 $L\le C T$，常数绝对。不要求 $w$ 离两端有距离，也不需要 $w$ 到任一端的角费用有界。

为证上界，取两份独立的角变量，写成 $\theta+\phi,\theta-\phi$。两份图用同一条原边时，设其两端的角差在两图中的半和、半差分别为 $a,b$，则指数中的两项合为 $2J\cos a\cos b$。场边也作同样变换，将标签角的半和放到 $\theta$ 图、半差放到 $\phi$ 图。对每条边展开指数，记重数向量为 $n$，用
$$
      A_n(\gamma,\eta)
        =\int\prod_e \cos^{n_e}(\nabla_e\theta)\,d\theta
$$
表示三个标签角取 $w:0,u:\gamma,v:\eta$ 时的积分。写 $a=\pi/4$，则
$$
 \begin{aligned}
             Z_{+-} Z_{00}
                  &=\sum_n c_n A_n(a,-a)^2,\\
             Z_{+0} Z_{0-}
                  &=\sum_n c_n A_n(a,-a) A_n(a,a),
             \qquad c_n=\prod_e(2J_e)^{n_e}/n_e! .
 \end{aligned}
$$
由于半和半差来自两份未积分标签的实提升，出现的角正是上列各项。内部的整数环面变换为满同态，故仍使用乘积 Haar。按[实色配对](../../walsh/finite/mark.md#对齐开路与双标记)，$A_n$ 的每一项为非负系数乘各开放路的端点积。三个指定方向彼此夹角不超过 $\pi/2$。从 $(a,-a)$ 改到 $(a,a)$ 时，只有 $u,v$ 之间的点积从零升到一，其余不变。故
$$
           0\le A_n(a,-a)\le A_n(a,a),\qquad
                 Z_{+-} Z_{00}\le Z_{+0} Z_{0+}.
$$
末步用了横轴反号对称。于是 $L\le\log(Z_{++}/Z_{+-})$，再用[同、异号差 (1)](quadrant.md#第三象限的零点控制正背景中的真实横向穿越)即得 (1) 的最后一项。

## 四份混合压强同时受控

写 $P_{\alpha\beta}=\log Z_{\alpha\beta}$，定义
$$
        M_{\alpha\beta}
          = P_{\alpha\beta}+P_{\varnothing\varnothing}
                  -P_{\alpha\varnothing}-P_{\varnothing\beta}.
$$
两色非负场下同色协方差非负、异色协方差非正，如[两组横场](orthogonal.md#两处同向的横场)。因此
$$
     L=M_{00}+M_{++}-M_{0+}-M_{+0}
       = |M_{00}|+|M_{++}|+|M_{0+}|+|M_{+0}| .                    \tag{2}
$$
这也证明 $L\ge0$。特别是两个纯横场的混合压强在任意纵向背景下至多 $C T$，只要 $T\le1/8$。与[任意大小的粗界](orthogonal.md#两处同向的横场)合用，既保留远离时对接触任意强背景的统一常数，也得到小指定曲率下的趋零。原格两端为互离点集时可送至硬极限。

## 整象限比较

更一般地，令 $a_i=(a_{iX},a_{iY}),b_i=(b_{iX},b_{iY})$ 为逐点方向各异的两批场，满足
$$
         0\le a_{iX},a_{iY}\le u_i,\qquad
         0\le b_{iX},b_{iY}\le v_i .
$$
以 $p(a,b)$ 表保留第一色背景 $w$ 后添加这两组场的对数配分。则任取两种 $a,a'$ 和两种 $b,b'$ 均有
$$
   \boxed{\quad
   |p(a,b)+p(a',b')-p(a,b')-p(a',b)|\le L .
       \quad}                                                       \tag{3}
$$
用在互离的硬端 $A,B$ 时，两份角型 $\xi,\eta$ 的各角满足 $0\le\theta\le\pi/2$，则
$$
            \left|\log
            \frac{d\mu_w(\xi,\eta)}
                 {d\mu_w(\xi)\,d\mu_w(\eta)}\right|
                             \le L(A,B\mid w) .                     \tag{4}
$$
右端为两组硬端的 (1)。也可将整个象限同时换成 $-\pi/2\le\theta\le0$。这里以活动点上的乘积 Haar 为参考。

具体地，各组场的偏序取第一色增加、第二色减少，记各自最小元为 $a^-,b^-$，即 $uY,vY$，最大元为 $a^+,b^+$，即 $uX,vX$。由上述协方差符号，$p$ 对两组有递增差分。减去两项单变量函数和常数后可假定 $p(a^-,b)=p(a,b^-)=0$。此时 $p$ 还对每组递增，且
$$
                   0\le p(a,b)\le p(a^+,b^+)=L .
$$
由递增差分，
$$
 \begin{aligned}
    L-p(a,b)
       &\ge p(a^+,b^+)-p(a,b^+)\\
       &\ge p(a^+,b')-p(a,b')
        \ge p(a',b')-p(a,b') .
 \end{aligned}
$$
再用 $p(a',b)\ge0$，得到 (3) 的一个方向，交换 $b,b'$ 即得另一边。此处未要求 $a,a'$ 或 $b,b'$ 彼此可比。取 $a',b'$ 为零场并送两组目标到所给真角即得 (4)。
