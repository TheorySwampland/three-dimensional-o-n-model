# 一枚标记闭桥读出全频有效 Hessian 的首项

**研究推导，待复核。** 在[正裸质量的窗口](hop.md#参数和目标)每层先送周期。设
$$
       \nu\downarrow0,\qquad 0<\lambda\le c_0\nu,\qquad
                      0<g^2\le C_0\nu .
$$
$c_0$ 足够小，$C_0$ 可固定任意。记 $a=4\pi^2/g^2$，在格步长度上定义
$$
                    \nu_{\rm eff}=\nu+(8\lambda+g^2)G_* .           \tag{1}
$$
本页得到这个有效参数在首阶极化中的具体含义。$\lambda$、$g^2$ 可与 $\nu$ 同阶，不能一开始去掉软标量自交或圈的 Maxwell 相位。

## 结论

按边中点 Fourier 约定，在 $p\ne0$ 记 $R(p)$ 为格上 $*d$，$P(p)$ 为到无散方向的投影，$\Lambda(p)=4\sum_i\sin^2(p_i/2)$。对任意单位横向向量 $h$，取键向量 $v=R(p)^* h/\Lambda(p)$，于是 $R v=h$，$|v|=\Lambda^{-1/2}$。令 $K^{(s)}(p)$ 为自由复标量吸收跳跃对角后站权 $e^{-(3+s)y}$ 的闭路流协方差，等价于负对数配分对键角的 Hessian，$s>0$。则对[零频均化矩阵](resolvent.md#单频率的分解)的横向块有
$$
       \boxed{\quad
       \frac{h^*(\mathcal A(p)-a I)h}{(2\pi)^2}
                  = v^* K^{(\nu_{\rm eff})}(p)v+o(\nu^{-1/2}) .
               \quad}                                              \tag{2}
$$
误差在整个基本胞 $p\ne0$ 和所有上述 $h$ 一致。$\mathcal A$ 是先在固定参数下取热力学极限所得。自由 Hessian 的归一及外推到零频见[极化公式](polarization.md)。

## 去掉随机预解式

令 $B=V''(Z)$，$Z$ 为固定零周期的平衡真空。由[闭游走作用界 (3)](hop.md#参数和目标)取
$K=C\nu^{-1/2}\log^2(2/\nu)$，
故 $\|B\|\le K$，$\zeta=K/a\to0$。在[矩阵定义 (2)](resolvent.md#单频率的分解)中，以 $(E B)(p)$ 替换 $\mathcal A(p)-aI$，误差至多 $C K^2/a=o(\nu^{-1/2})$。在 $B$ 各局部项的期望中，还可把 $Z$ 换为协方差 $a^{-1}P$ 的高斯，误差仍为 $O(K^2/a)$。

给出第二步的理由。在有限环面上，对任意 $\operatorname{ran}P$ 内单位向量 $u$ 置 $Y=\sqrt a(u,Z)$。其特征函数 $\varphi$ 由积分分部满足
$$
         \varphi'(s)+s\varphi(s)
                     =-i a^{-1/2} E[(u,V'(Z))e^{isY}] .
$$
右侧绝对值至多 $C K/a$。确实均值由偶性为零，方差由强凸的 Poincaré 界至多 $K^2/(a-K)$。也可按[同噪声扩散](dynamics.md#同步的有限维平衡过程)，对这枚 Lipschitz 常数 $K$ 的读数，时长 $t$ 的半群平均的 Lipschitz 常数至多 $K e^{-(a-K)t}$，沿平衡过程积分平方范数的导数即可得该方差界。求解一阶方程，$\sup_{s\ge0}e^{-s^2/2}\int_0^s e^{v^2/2}dv<\infty$，故特征函数误差对任意线性相位都至多 $C K/a$。此处对局部项直接用[绝对连通展开](hop.md#绝对连通展开)及其相位系数的绝对行和，总代价如上。

固定参数后可先截断总步数，再送体积及撤截断。对连通表 $\Gamma$，高斯替换后的相位期望恰为
$$
              \exp\{-g^2\mathcal E(j_\Gamma)/2\},
                 \qquad \mathcal E(j)=(j,Gj) ,
$$
其中 $j_\Gamma=\sum_{\omega\in\Gamma}j_\omega$。事实上任一整数填面 $S$ 有 $R^*S=j$，因而 $\|PS\|^2=(j,Gj)$，且 $(2\pi)^2/a=g^2$。每次沿横向 $h$ 对填面相位求导也只读 $2\pi i(\widehat j,v)$。对一枚圈记
$B(\omega)=(\widehat j_\omega,v)$，
其模满足[闭桥界 (2)](walk.md#结论)。负对数作用的二阶导数带回正号。故 (2) 左边在所述误差内等于连通展开每体积的和，标记因子为
$$
       \left|\sum_{\omega\in\Gamma}B(\omega)\right|^2
                         e^{-g^2\mathcal E(j_\Gamma)/2}.             \tag{3}
$$


## 其余圈的绝对估计

沿用[根树估计](hop.md#绝对连通展开)的 $T_\omega,L_\omega,h(\omega)=\nu T_\omega/4$。对非负的第二标记 $D(\omega)$，令
$$
           d(D)=\sup_x\int L_\omega(x)D(\omega)
                               e^{1+h(\omega)}\,d\zeta(\omega).
$$
对给定根圈 $\omega$，连通表中其余圈的 $D$ 之和按绝对根树积分至多
$$
             C\lambda T_\omega\,d(D)\,e^{h(\omega)}.                \tag{4}
$$
从根到第二标记取唯一路径，路径外每个结点所分出的子树用 $e^h$。末步给不超过 $2\lambda T\,d(D)$，再往根回退一步最多再乘 $2\lambda d(T)$。由指数停留时间与 $p_l(0)\le C l^{-3/2}$，有
$$
 \begin{aligned}
       d(T)+d(|B|)&\le C\nu^{-1/2},\\
       d(\sqrt{\mathcal E})&\le C\log(2/\nu),\qquad
       d(1)\le C .
 \end{aligned}                                                       \tag{5}
$$
例如 $L_\omega(x)$ 对根位置求和即总时间，访问段加权后仍为率 $3+3\nu/4$ 的独立指数时间，有步圈按每体积求和的基准为
$C e^{-c\nu l}p_l(0)/l$。$|B|,\sqrt{\mathcal E}$ 的平均分别至多 $C l,C\sqrt l$，由[闭桥矩界](walk.md#结论)。无步圈用附加 $T$ 消去零点。故只需 $2\lambda d(T)<1/2$，固定窗内小 $\nu$ 自动满足。路径长度求和得 (4)。

(3) 中两枚不同圈的交叉项总绝对值至多 $C\lambda d(|B|)^2=O(1)$，先标记第一圈再用 (4)。对同一圈的模方，删去 (3) 指数中其余圈的电流。每个表的相位期望误差至多
$C g\sum_{\omega'\ne\omega}\sqrt{\mathcal E(j_{\omega'})}$，
由高斯积分的线性相位差即得。因此总误差至多
$$
              C g\lambda\log(2/\nu)
                 \int_{\rm 单位体积}|B(\omega)|^2 T_\omega
                                         e^{h(\omega)}d\zeta(\omega)
           \le C' g\lambda\nu^{-3/2}\log(2/\nu)
                    =o(\nu^{-1/2}).
$$
末步仍是 (5) 的求和，只把 $|B|$ 换为平方。

## 带一枚固定根圈的背景

现在其余圈的相位全部消去。记 $\mathcal L_x$ 为[停留时间圈气体 (4)](hop.md#每次访问附一段停留时间)在无键源时的占时和。对有步根圈，除去自己的自作用和磁通因子，剩余连通和精确等于
$$
                  E_{\rm 物}\exp[-2\lambda(L_\omega,\mathcal L)] .
                                                                    \tag{6}
$$
确实在只含无相位的配分中另加一份可微根活动度，在零处对对数微分。给定根的所有相互作用与原配分取比，得到 (6)。可先在有限环面截断无步圈，再用根树界取极限。

有
$$
        E_{\rm 物}\mathcal L_0\to 2G_*,\qquad
        \|\operatorname{Cov}_{\rm 物}(\mathcal L)\|
                                            \le C\nu^{-1/2}.       \tag{7}
$$
对均值以占时标记一圈。无相互作用的结果为
$\sum_{l\ge0}(3/(3+\nu))^l p_l(0)/(3+\nu)$，
包含无步圈，故趋于 $2G_*$。对每固定 $l$，(6) 趋一，因为背景均值至多自由值，见 (6) 自身的上界一与自作用非负；亦可直接用标记后删圈。根自作用也趋一，自由尾可统一控制。对协方差，用两次占时导数的连通展开，按绝对值求一行和。同圈项至多 $d(T)$，异圈项用 (4) 至多 $C\lambda d(T)^2$。这是指数矩在原点附近的真实微分，固定 $\nu$ 时可先用停留时间指数的余量，有限环面后作局部极限并保留行和界。得到 (7)。

由 (7) 及 $e^{-x}$ 在非负轴上的 Lipschitz 性，(6) 可换成
$e^{-4\lambda G_* T_\omega}$，
绝对误差至多
$$
             o(\lambda) T_\omega+C\lambda\nu^{-1/4}\|L_\omega\|_2 .
$$
乘 $|B|^2$ 用[闭桥矩界 (2)](walk.md#结论)求和，第一项为 $o(\lambda)\,O(\nu^{-3/2})$，第二项为 $O(\lambda\nu^{-1/4}\nu^{-1})$，合计 $o(\nu^{-1/2})$。


## 单圈的极限

余下的表达式是
$$
   \sum_{l\ge1}\frac{p_l(0)}l\left(\frac3{3+\nu}\right)^l
     E_{\rm 桥}
      \left[ |B|^2
          e^{-\lambda\sum_x L_x^2-4\lambda G_*T
                                      -g^2\mathcal E(j)/2}\right].
                                                                    \tag{8}
$$
先限于 $\delta\le\nu l\le D$。由[桥的大数极限 (1)](walk.md#结论)，按概率一致地，三个指数的负值之和可换为
$$
            \frac l3 (4\lambda G_*+4\lambda G_*+g^2G_*) .
$$
取指数后的误差有界，$|B|^2/l^2$ 的二阶矩对全部动量一致有界，故乘入后总误差为 $o_{\delta,D}(\nu^{-1/2})$。同一区间的两个指数重量相乘，等价于 $(3/(3+\nu_{\rm eff}))^l$，由 $l\,O(\nu^2)=o(1)$。在所删两端用 $C\sum e^{-c\nu l}l^{-1/2}$，代价分别是 $C\sqrt{\delta}\,\nu^{-1/2}$ 和 $C e^{-c'D}\nu^{-1/2}$。依次放开截断，(8) 即为参数 $\nu_{\rm eff}$ 的自由圈气体对所给键方向的二阶矩。这是 (2)。

上述三个首项中，两个 $4\lambda G_*$ 分别来自同一圈自交与其它圈的背景占时。最后的 $g^2 G_*$ 来自真正的无散高斯曲率。这里只在 $\lambda,g^2=O(\nu)$ 且 $\lambda/\nu$ 充分小时对零频乃至整个动量区同时取得误差。
