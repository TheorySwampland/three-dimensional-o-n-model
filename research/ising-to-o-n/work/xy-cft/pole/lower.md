# 二荷邻接一枚反号磁腿的强降阶

**研究推导，待复核。** 在[两端强点裂](strong.md)的三维临界自由 XY 非零全格距极限中，$G(x,y)=|x-y|^{-q}$，$D_2=q+\alpha$。令 $h$ 是[单端首项](asymptotic.md)。

## 远端常数

存在 $\gamma>0$，使
$$
 \boxed{\quad
     d(u,v)=\frac{h(u,v)}{G(0,u)G(0,v)},\qquad
     \left|d(u,v)-\gamma |u|^{-\alpha}\right|\le \gamma |v|^{-\alpha}.
        \quad}                                                      \tag{1}
$$
更一般地，$A$ 在有界集合内，两腿间距为一，$p/s\to0$，$s/R\to0$，$|u|=s,|v|=R$，则
$$
           F(p A,u+v)=
             (\gamma+o(1))p^\alpha s^{-D_2}R^{-q}.                  \tag{2}
$$
式中 $u+v$ 表两个位置标签。误差对所有方向和两个比值各自趋零的方式一致。

确实，给 $F(p A,u+v)$ 除以 $p^\alpha G(p a_1,u)G(p a_1,v)$，由[裂腿三角 (3)](split.md#裂腿三角和短段)所得函数有三角不等式。令 $p\to0$ 得 $d$ 也满足三角不等式。另由[外窗单端界 (3)](history.md#结论)及[固定倍率的幂次](exponent.md#一个固定倍率序列决定真二荷指数)，上述除法后的函数在 $|u|,|v|\ge L$ 时一致至多 $C L^{-\alpha}$，只要 $p$ 相对 $L$ 足够小。每一组几何先在格点取极限，这个界与两外腿的距离比无关。

因此 $d(u,v)$ 在 $|v|\to\infty$ 有极限，由旋转及伸缩必为 $\gamma |u|^{-\alpha}$。若 $\gamma=0$，用无穷远作中间点即有 $d\equiv0$，矛盾。同一三角直接给 (1)。为证 (2)，以 $s$ 作长度单位，把 $v$ 换成距离固定为 $L$ 的腿，$(2)$ 中取极限前的归一化读数由同一三角最多改变 $C L^{-\alpha}$。先固定 $L$ 用单端首项，再送 $L\to\infty$ 即得。这避开了对碰撞余项相对于一条任意远腿的先验假设。

## 两种独立的内尺度

取固定反射面一侧的 $x$，令 $u=x+s e$，$|e|=1$，$p/s\to0$，$s\downarrow0$。有反射空间范数收敛
$$
 \boxed{\quad
       s^{D_2}p^{-\alpha} Z(x+p a_1) Z(x+p a_2)\bar Z(u)
                                 \longrightarrow \gamma Z(x).
       \quad}                                                       \tag{3}
$$
允许 $A,e$ 随列变动，$A$ 满足 (2) 的条件。若使用先取二荷再降阶的记号，读数为 $s^{D_2}\Psi(x)\bar Z(x+s e)\to\gamma Z(x)$。联合极限 (3) 不依赖于先在同一个反射空间定义两个无界算符的乘积。

记 $P=x_1+x_2$ 为两枚近正腿，$Q=y_1+y_2=\theta P$，$v=\theta u$，$y=\theta x$。未归一化的反射平方范数是 $J=C(P-Q-u+v)$。用[六点差向交换](gram.md#一个带相对误差的两团分解)，有
$$
 G(x_1,y_1)J\le F(P,Q) C(x_1-y_1-u+v)
                     + F(P,y_1+u) F(Q,x_1+v).
$$
第一项至多 $C p^{2\alpha}s^{-2q}$，由[两端强点裂 (1)](strong.md#结论)及普通 Wick 得到。乘上 $s^{2D_2}p^{-2\alpha}$ 后为 $O(s^{2\alpha})$。第二项在相同乘子下由 (2) 趋于 $\gamma^2G(x,y)^2$。因此 (3) 左边的平方范数上极限至多为 $\gamma^2G(x,y)$。同时与 $Z(x)$ 的内积由 (2) 趋于 $\gamma G(x,y)$，相减即得 (3)。

## 真格点二荷的相对降阶

有完全在格点上的类似结果。取 $x$ 到某坐标反射面距离 $R$，$u$ 距 $x$ 为 $s$，$1\le s\ll R$。写 $A(u-x)$ 为[无限臂一访](../drift/cone.md)而非位置对。用格点反射范数，有
$$
 \left\|\frac{z_x^2\bar z_u}{A(u-x)}-z_x\right\|_{\rm ref}^2
               \lesssim G_{x,\theta x}(d_R/d_s)^2 .                 \tag{4}
$$
此处只需[全尺度近纪录的条件 (1)](history.md)。为证令
$$
       c=H_{u,\theta x}(x)/G_{x,\theta x}.
$$
反射投影到 $z_x$ 所得恰为 $c z_x$。用同一六点式，扣去这份投影后，余向量平方范数至多 $C b_R^2 a_s^2/a_R$。又由[无穷远三角 (2)](../drift/cone.md#小锥和两端)，
$|c-A(u-x)|\le G_{xu}t(\theta x-x)\lesssim a_s d_R$。因 $A(u-x)\asymp b_s$，合并即得 (4)。实际磁场全列下，(4) 中的比值有严格相对幂降。
