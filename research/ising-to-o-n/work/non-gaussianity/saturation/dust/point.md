# 外端在另一个纪录环带时单点与窗的比较

**研究推导，待复核。** 沿用[半正定距离](metric.md)的三、四分量、W、$r\le s$。$r$ 是 $p=1+\eta$ 的时间纪录，$s$ 只需为一个宽二荷纪录。固定 $0<a<A<\infty$，令外点 $w$ 满足 $as\le |w|_\infty\le As$。则一致有
$$
  \boxed{\quad
     T_0(u_{r,0},w)=T_0(u_{r,0},u_{s,0})+o(c_r),\qquad
     \frac{1+c_s/c_r}{2}-o(1)\le
             \frac{T_0(u_{r,0},w)}{c_r}\le1+o(1).
           \quad}                                                   \tag{1}
$$
允许正权混合环带内的任意多个外点。即使 $s/r\to\infty$，也没有任何额外的外端响应下界。证明要点是给距离 $s$ 远处的一荷测试保留近端的 $c_r$ 因子，再将点平滑为比例很小的 $s$ 级窗。直接按反射范数在 $r$ 尺度作 Cauchy 会损失两尺度普通轴值之比。

## 粗界及反射范数

若 $s/r$ 有界，沿固定比例的聚点由[磁链](../../tensor/apply.md)及[磁窗近对](../../offdiagonal/window.md#排除一枚磁腿碰到二次标记)即得 (1)。一般情况先取 $s/r\to\infty$，写 $u=u_{r,0}$，$v=u_{s,0}$，$a_r=V(0,u)$。在整个外环带
$$
       V(0,w)\asymp g_s,\qquad T_0(v,w)=c_s+o(c_s).
$$
这是使用外端自己的宽纪录。由[距离平方 (3)](metric.md#结论)及 $T_0(w,w)\ge0$，有
$$
 \|e_0(u)-e_0(v)\|\le C\sqrt{c_r},\qquad
 \|e_0(v)-e_0(w)\|\le C\sqrt{c_s}.
$$
该处 (3) 的代数式只用了 (2)，故外端仍可用宽纪录。于是
$$
    T_0(u,w)=T_0(u,v)+T_0(v,w)-c_s
                    -(e_0(u)-e_0(v),e_0(w)-e_0(v))
                    \lesssim c_r .                                 \tag{2}
$$

为比较外点的平移，令 $\mathcal O=\zeta_0^2\bar\zeta_u$。沿任一坐标方向在距零点 $d\asymp s$ 处取镜面 $\vartheta$。有
$$
              \langle\mathcal O\,\vartheta\overline{\mathcal O}\rangle
                                \le C c_r^2 a_r^2 g_s .             \tag{3}
$$
具体地在[带背景六点式 (2)](../../../large-charge/labelexchange.md#三角不等式)取背景 $0-\vartheta0$，另外一对普通端用正腿 $\vartheta u$ 和负腿 $u$。该式对窗口成立，可按窗权对逐点不等式取二阶范数，用三角不等式。记 $b=\vartheta0$，$G=V(0,b)$，$F=\langle\zeta_0\bar\zeta_b\zeta_{\vartheta u}\bar\zeta_u\rangle$。则
$$
   \sqrt{G\langle\mathcal O\,\vartheta\overline{\mathcal O}\rangle}
      \le \sqrt{K_{\rm lat}(b)F}
                    +\sqrt{2 B_0(u,b)\, 2 B_b(\vartheta u,0)} .
$$
由普通配对
$F\lesssim a_r^2+G V(u,\vartheta u)\lesssim a_r^2$，因为 $a_r\asymp r^3g_r$ 且跨面普通腿至多 $C g_s$。又 $G\asymp g_s$，$\sqrt{K_{\rm lat}(b)}\lesssim b_s\lesssim c_r g_s$，最后一步正是[跨倍率比较 (2)](metric.md#结论)。右边的三点用 (2) 和镜像对称。平方除以 $G$ 得 (3)。

## 平滑外点

由[跨空带的微分](../../../continuity/prediction.md#跨空带的微分)，若 $|z-w|_\infty\le\epsilon s$，$\epsilon$ 充分小，则
$$
     |\langle\mathcal O(\bar\zeta_w-\bar\zeta_z)\rangle|
                                 \le C\epsilon c_r a_r g_s .
$$
这里将 $\mathcal O$ 与外点之间的同向转移留出长度至少 $c s$，两端的向量范数由 (3) 与 $\sqrt{g_s}$ 控制。具体地在 $w$ 的最大坐标方向作切面，把法向位置变化写成 $e^{-tH}$ 的差，切向写为平移酉群的差。每一步分别付 $E$ 或对应切向动量的绝对值，联合谱锥将后者也压成 $CE$，由 $\sup_{E\ge0} E e^{-c s E}\lesssim1/s$ 即知。普通二点同样可取 $C\epsilon g_s$ 的误差。故对支在 $w+Q_{\epsilon s}$ 的任一非负非零窗 $\tilde v$ 有
$$
               |T_0(u,w)-T_0(u,\tilde v)|\lesssim \epsilon c_r .
                                                                    \tag{4}
$$
取 $\tilde v$ 为该小盒中固定相对形状的光滑窗，先固定 $\epsilon$。外端磁链给
$$
       T_0(v,\tilde v)=T_0(\tilde v,\tilde v)+o(c_s)=c_s+o(c_s).
$$
对环带内移动窗也成立，反例列可取出 $w/s$ 的极限，利用非负大窗逼近。故 $\|e_0(v)-e_0(\tilde v)\|=o(\sqrt{c_s})$，在 (2) 的等式里用 $\tilde v$ 代替 $w$，得 $T_0(u,\tilde v)=T_0(u,v)+o(c_r)$。送 $\epsilon\downarrow0$ 得 (1) 第一式。第二式由距离平方非负及[跨倍率上界](metric.md#结论)给出。

同法若只将 $u$ 换成 $r$ 级任一非零非负光滑紧支窗，(1) 的中间量和两端值均只变 $o(c_r)$。理由是两份内窗向量距离为 $o(\sqrt{c_r})$，与 $e_0(w)$ 的距离按 (2) 的方法是 $O(\sqrt{c_r})$，再用距离平方和各自对角元即可。
