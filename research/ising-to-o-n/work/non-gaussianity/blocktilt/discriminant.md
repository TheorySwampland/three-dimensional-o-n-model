# 固定外窗后真实三荷沿内尺度的相对界

**研究推导，待复核。** 取[中间反号腿](bystander.md#结论)的三维零场最近邻球面、固定有限整数 $N\ge3$、偶周期磁化率端点原温度周期热力学极限与 W。用相同的宽纪录 $u\ll r\ll s$，$u,r$ 的磁核有向外正则半径。以标准光滑轴盒 $H_s$ 作唯一外窗，$G(0,H_s)=1$。写
$$
       T(f,h,k)=\frac16\pi[z_{H_s}^3\bar z_f\bar z_h\bar z_k],
        \quad L_v=T(P_v,P_v,P_v),\quad d_v=b_v/g_v ,
$$
其中 $P_v$ 为 $v$ 级有界密度紧支概率窗。允许再把最内窗 $P_u$ 换成 $\delta_0$，这时约定 $d_u=\sqrt2$。取
$$
        q=d_r/d_u,\qquad
        F(q)=3q-2+2(1-q)^{3/2},\quad
        f(q)=3q-2-2(1-q)^{3/2}\qquad(0\le q\le1).
$$

## 结论

有
$$
   \boxed{\quad
   \max\{0,f(q_*)\}\le\liminf\frac{L_u}{L_r}
    \le\limsup\frac{L_u}{L_r}\le F(q_*)
                                  \quad(q\to q_*).
       \quad}                                                       \tag{1}
$$
在 $q\to0$ 时还可保留二次单位，
$$
              \boxed{\quad L_u\le(3/4+o(1)) q^2 L_r .\quad}          \tag{2}
$$
这两式保留实际 $L_r$，无需 $L_r/(d_s/d_r)^2$ 有正底。真点情形只需 $r\ll s$。

若沿宽纪录 $d_r\to0$，则在上述 $r\ll s$ 上还有
$$
         \boxed{\qquad
            T(\delta_0,\delta_0,\delta_0)=o(d_r^2 L_r) .
                    \qquad}                                       \tag{3}
$$
当 $d_s/d_r\to0$ 且 $L_r=o((d_s/d_r)^2)$ 时，这比仅用[微观三荷消失](../duplicate/boundary.md#结论)的 $o(d_s^2)$ 更强。

## 一个三次式

将 $P_r$ 先换成与原点有正距的一座固定同侧小盒上的光滑概率窗 $h$。$T(h,h,h)/L_r\to1$，由[纯弱远幂](absolute.md#纯弱远幂)。在 $r,s$ 间用[内窗回归 (4)](middle.md#两枚与三枚的磁回归)，[真点余项消失](../duplicate/thirdshell.md#结论)及[中间腿 (1)](bystander.md#结论)给该式 $a=0$。因此
$$
        T(P_u,P_u,h)=(1+o(1))q L_r .
$$
真点版本直接用所引真点余项式。另有
$$
        T(P_u,h,h)=(1+o(1)) L_r .
$$
确实在[相反方向比较中的一枚真根](opposite.md#初始表的方向值)中对 $X^3 Y$ 取两枚普通反号腿的系数即可。移动到 $u$ 级盒内的任意单点沿用同一平移，误差在该盒上一致，故可对 $P_u$ 平均。

在[两荷稳定逼近](../../continuity/cone-source.md#平面荷的逼近系数)上固定三枚 $H_s$ 的正标签，反号指数源取两窗 $h,P_u$ 的线性组合。按总荷只剩三次，故给出非负系数齐次实稳定式。将 $P_u$ 的系数定为一，则
$$
        p(x)=\frac{T(P_u+xh,P_u+xh,P_u+xh)}{T(h,h,h)}
                     = x^3+3a x^2+3c x+b
$$
只有实根，$a=1+o(1),\ c=(1+o(1))q,\ b=L_u/T(h,h,h)$。因此
$$
        a^2\ge c,\qquad
             |b-3ac+2a^3|\le 2(a^2-c)^{3/2}.
$$
这给出 (1)，并有 $q_*\le1$。当 $c\to0$，上界为
$$
       3ac-2a^3+2(a^2-c)^{3/2}
                       =\frac{3c^2}{4a}+O(c^3).
$$
在格点的实际 $a,c$ 上展开即得 (2)，不必让 $a$ 的误差小于 $q$。

## 迭代

由[宽纪录的共同极限](floor.md#结论)，若 $d_r\to0$，可在 $r$ 内再选任意给定数目的宽纪录
$$
           v_1\ll\cdots\ll v_m\ll r,\qquad
                  d_{v_{j+1}}/d_{v_j}\to0,\quad d_r/d_{v_m}\to0 ,
$$
每处都有向外正则半径。确实先取有向外正则半径的无穷列，可按[内侧选取](inside.md#内侧再取一份纪录)获得。再让每个前项沿该列趋无穷足够慢，依次从外向内选即可。所有尺度共用原来同一 $H_s$，所以对相邻两层依次用 (2)，最后由真点至 $v_1$ 再用一次，得
$$
        \limsup\frac{T(\delta_0,\delta_0,\delta_0)}{d_r^2 L_r}
                           \le \frac12(3/4)^{m+1}.
$$
每次只须固定 $m$ 取子列，再令 $m$ 任意，即证 (3)。

若固定 $u,r$ 两列且 $q\to0$，并能在其间加任意多个同样比值趋零的宽纪录，亦有 $L_u=o(q^2 L_r)$。另在 $0<q_*<1$ 时，若可按[荷比细分](../duplicate/interpolate.md#细分条件)取任意细的中间纪录，则
$$
                    L_u/L_r\to q_*^3 .
$$
事实上可先将中间纪录作所引的内缩，保持 $d$ 比值；对每一小段的两端用 (1)，有 $L_{\rm in}/L_{\rm out}=1-3(1-q_j)+O((1-q_j)^{3/2})$ 于系数极限。故对数累积的误差受 $C\sqrt\epsilon|\log q_*|$ 控制。这一相对结论同样允许 $L_r\to0$。
