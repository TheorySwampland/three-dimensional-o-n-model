# 若直接系数不等二，每个中间档都要保留一项

**研究推导，待复核。** 取[双臂都非空](live.md)的全部假设，特别是三维最近邻、有限 $N\ge3$、偶周期磁化率端点、W、二进可积牛顿尺度 $r\ll s$、$s g_s/(r g_r)\to1$ 及相对单位下的秩一条件。只研究 $c_s/c_r\to0$ 的分支，其中 $c_l=b_l/(\sqrt2 g_l)$。外端取轴点 $w=s e_1$。真三荷的纪录和投影均非本页假设。

记 $z=s^1+\mathrm i s^2$。取固定非负光滑概率密度 $p_0$，支在 $Q_1$，令 $p(i)=r^{-3}p_0(i/r)$，可使格点总质量精确一。$f=p/\sqrt{g_r}$。设
$$
 h=\langle\bar z_w^2 z_f^2\rangle,\quad K=\langle\bar z_w^2 z_0^2\rangle,
        \qquad k=\lim\frac{2K}{h c_r g_r}>0,\qquad
                            A=\frac{1+4/k}{3} .
$$
这里 $k$ 是[第一枚时间](finite.md#结论)的常数，缩窗系数则为 $b=2/k$。

## 结论

取任一中间二进 $r\ll t\ll s$，满足 $c_t/c_r\to x>0$。令 $y$ 为任一与原点相距正比 $t$ 的格点。定义
$$
         e_t(y)=
           \frac{\langle z_0^2 z_p\bar z_y\bar z_w^2\rangle}
                             {3K\,V(0,y)},\qquad
          V(0,y)=\langle z_0\bar z_y\rangle .
$$
则 $e_t(y)$ 有界，每个极限 $e$ 都有
$$
                     (A-e/x)^2\le 2A-1 .                            \tag{1}
$$
特别若 $k\ne2$，则
$$
  \boxed{\qquad
       \liminf\frac{e_t(y)}{c_t/c_r}
              \ge \frac{(A-1)^2}{A+\sqrt{2A-1}}>0
                         \qquad(x>0).
        \qquad}                                                      \tag{2}
$$
右边与 $x$ 无关，允许在格距极限后令 $x\downarrow0$。固定正比例环带中取任意一根非负窗替代 $y$ 时，用该窗到原点的二点作分母，结论仍成立。特别若有一列 $x$ 使左边趋零，就能证明 $b=1$。本页不给出该消失。

## 中间尺度与母式

[两个端点的共同性](bound.md#两个端点已足以保证中间尺度的条件)使所有中间二进半径都有共同常数的可积二荷纪录，且与两端的磁振幅相合。各固定 $0<x<1$ 均可取到，取首次下降至 $x$ 即可，因相邻比一致趋一。事实上 $c_r\to0$，否则在一处 $c_s$ 充分小之后还有任意大的 $r'$ 使 $c_{r'}$ 有正下界，违反[普通增长 (1)](../twoplane/regular.md#结论)给出的 $c_{r'}\lesssim c_s$。

对光滑非负径向母窗 $\psi$，支撑在距原点 $4$ 至 $5$ 之间，取 $(G*\psi)(0)=1$。置
$$
   R(i)=\frac{\psi(i/r)}{r^3g_r},\qquad
             T=\delta_y/V(0,y),\qquad S=\delta_w/V(0,w).
$$
牛顿壳定理给 $G*\psi$ 在 $p_0$ 支撑上等于一。设
$$
 \begin{aligned}
    L(F,F')&=\frac{\langle z_0^2\bar z_F\bar z_{F'}\rangle}{2c_r},\\
    Q(F,F',F'')&=\frac{\langle z_0^2 z_p
                         \bar z_F\bar z_{F'}\bar z_{F''}\rangle}{6c_r},
       \qquad m=L(S,S)\sim c_s^2/c_r .
 \end{aligned}
$$
与[三档的半平面式 (2)](ratio.md#半平面和传递的三个输入)同理，给定非负窗的组合 $F$，当每个参数都在上半平面，
$$
                          \operatorname{Im}\frac{Q(F^3)}{L(F^2)}
                                                        \ge0 .       \tag{3}
$$
只须在稳定式中冻结 $z_0^2$，另加一枚 $z_p$，各正系数滤过允许使该窗不是真点。

需要的各项如下。
$$
 \begin{aligned}
    L(R,S)&\to1,& L(T,S)&\to x,\\
    Q(R,R,S)&\to1,& Q(R,T,S)&\to x,& Q(T,T,S)&\to0,\\
    Q(R,S,S)/m&\to A,& Q(T,S,S)/m&=e_t(y).
 \end{aligned}                                                       \tag{4}
$$
下面逐项核对。

## 一根更远的腿

$L(R,S)$ 和 $Q(R,R,S)$ 用[单弱真实预测](../arrival/flux.md#两个远端可分别取真实预测)的单极传递即可。具体地，内侧分别取
$$
              \frac{z_0^2\bar z_R}{2c_r\sqrt{g_r}},
           \qquad
              \frac{z_0^2 z_p\bar z_R^2}{6 c_r\sqrt{g_r}} .
$$
距原点充分大固定倍 $r$ 的六张坐标面反射范数有界，由[相离多盒 (3)](side.md#有限多个相离内盒)在相同尺度的固定倍数上使用。再接 $\bar z_{[r\xi]}/\sqrt{g_r}$，对固定的大 $|\xi|$，由[分离磁链](../tensor/apply.md)和[普通窗积分](../offdiagonal/window.md)用 Wick 收缩。第一项近端单极系数为一。第二项有六个配对，每个都有一根远磁腿，其余各对的局部势都是一，故单极系数也为一。若 $p_0$ 不是径向窗，核至多比单极多 $O(|\xi|^{-2})$，在[一根腿传到更远壳](contract.md#一根腿放到更远壳)的横向通量中先取大固定层距再送该距离趋无穷即可。用该传递得到这两项。

对 $L(T,S)$ 改在 $t$ 级取 $z_0^2\bar z_T/(2c_r\sqrt{g_t})$。因 $y$ 与原点正比例分离且 $c_t/c_r$ 有界，仍有共同反射范数界。分离磁链给近端单极系数 $x$，同样得 $L(T,S)\to x$。

对 $Q(R,T,S)$，取内侧净一荷词
$$
                    U=\frac{z_0^2 z_p\bar z_R\bar z_T}
                                  {6c_r\sqrt{g_t}} .
$$
在距原点充分大固定倍 $t$ 的六张坐标面上其反射范数有界。为核对，将 $z_p$ 换成 $\sqrt{g_r} z_f$，
$\bar z_R$ 换成 $(\sqrt{g_r})^{-1}\bar z_{\sqrt{g_r}R}$。用[四盒式 (3)](side.md#有限多个相离内盒)，原点的 $r$ 盒净荷为二，$y$ 处净荷为负一。反射平方在除单位前至多
$$
                    C b_r^2\,g_r\,(g_t/g_r)^3
$$
（此处已把 $R,p$ 换成磁窗，$y$ 处只读裸点），正好消去 $U$ 与镜像的两份分母。

再接一枚与 $0,y$ 有 $t$ 级正间隙的负真点 $\bar z_{[t\xi]}$，先取 $|\xi|$ 充分大但固定，在与 $y$ 相反的开方向。用[两个不同远点的读数](../arrival/ratio.md#结论)及[固定阶混合腿](../arrival/mixed.md#将有界读数微分回有限阶)，内层的真二荷换成 $c_r$ 倍同点磁平方，两个普通远点在内侧的共同响应再付 $x$。因此
$$
                \langle U\bar z_{[t\xi]}\rangle/\sqrt{g_t}
                                    \longrightarrow x G(\xi).
$$
六个有编号接法中两枚远端都只能与内正端接合，留下的内负端在原点或 $p$ 上给一。

所用真二荷可先按内坐标在零点附近的一小球平滑，再回到真点。具体地，对所有内标签作共同平移至多 $C r$，先把远点逐个移回。每次移动用[空带微分](../../continuity/prediction.md#跨空带的微分)，在两枚远点分居内盒不同方向时可将任一远点单独隔开，另一侧及镜像的四盒估计仍与上式相同，故只付 $O_\xi(r/t)$。再把光滑内窗平移回去，按正包络及同一反射界只付内坐标中的平移模长。以上开方向可在 $y/t$ 取极限后选择。六面反射界使外部任一核聚点在充分大固定球外调和，由磁窗 $\Delta\phi$ 的分离范数趋零即可，故上述开方向已确定全部外部读数。对 $U$ 使用相同单极传递就得 $Q(R,T,S)\to x$。

再有 $Q(T,T,S)\to0$。取 $z_0^2 z_p\bar z_y^2\bar z_w$ 与 $z_0\bar z_y$，冻结各一枚 $0,y$，移动一枚 $0$ 得
$$
 \begin{aligned}
    V(0,y)\langle z_0^2 z_p\bar z_y^2\bar z_w\rangle
       \le{}&2 K(0,y)\langle z_0 z_p\bar z_y\bar z_w\rangle\\
             &+2\langle z_0^2\bar z_y\bar z_w\rangle
                            \langle z_0 z_p\bar z_y^2\rangle .
 \end{aligned}
$$
这里 $K(0,y)=\langle z_0^2\bar z_y^2\rangle\lesssim b_t^2$，普通四腿至多 $C g_t g_s$。末行两因子由[一近一远式 (3)](../twoplane/regular.md#结论)至多 $C b_t g_s$ 和 $C b_t g_t$。除去各份单位得 $Q(T,T,S)\lesssim c_t^2/c_r\to0$。

## 两根最远腿

按[第一次时间式 (4)](finite.md#在额外的一根轴上加实磁场)及[两臂都非空](live.md#结论)，有
$$
          \frac{\langle z_0^2 z_p\bar z_R\bar z_w^2\rangle}K
                                     \longrightarrow1+4/k .
$$
确实使用正磁窗 $f$ 和负磁窗 $\sqrt{g_r}R$。两窗的高斯缩并给一，两接入项合给 $4\ell/k=4/k$。若先按内位置测试使用此式，仍可用[同一枚二荷的平移](finite.md#恢复两种接入项)还原真点。用的是远点只移动 $O(r)$ 对应的 $(r/s)J_*/h=o(1)$，光滑内窗的移动照前按[双弱统一计费](joint.md#结论)控制。因此 $Q(R,S,S)/m\to A$。末项是定义。这样就证了 (4)。

## 在极点取二次式

把 $F=X R+Y T+(Z/m)S$ 代入 (3)，三次式乘 $m/3$、二次式乘 $m/2$。不含 $S$ 的项乘 $m$ 后趋零。二次式的相应系数由 (4) 及固定几何界有界。
三次式中 $Q(R^3),Q(R^2,T)$ 已由固定倍率及单腿论证得到上界，$Q(R,T^2)$ 用[两枚同端式 (1)](point.md#结论)，仍按上一节还原真点。最后 $Q(T^3)$ 用关于 $u$ 的实根多项式 $Q((R+uT)^3)$ 即可，三个根的倒数的相反数非负，和由 $3Q(R^2,T)/Q(R^3)$ 控制。

将三次式另除以 $M=1+e_t(y)+Q(S^3)/m^2$，取子列令
$$
                (1,e_t(y),Q(S^3)/m^2)/M\longrightarrow(a,d,j).
$$
约去公共 $Z$ 后，(3) 传到
$$
        \frac{a X^2+2a xXY+ Z(a A X+dY)+(j/3)Z^2}
                  {X+xY+Z/2}.
$$
对任意实 $Y,Z$，在 $X=-xY-Z/2$ 的留数非正，即
$$
       -a x^2Y^2+(d-a A x)YZ+\big[a(1/4-A/2)+j/3\big]Z^2\le0.
$$
若 $a=0$，先得 $d=0$，再得 $j=0$，与三数之和为一矛盾。故 $a>0$，两份未定系数一致有界。取 $e=d/a$，判别式给
$$
                   (A-e/x)^2\le 2A-1-\frac{4j}{3a}.
$$
这证明 (1) 及 (2)。若 $y$ 取非负混合，先逐真点使用 (1)，在所给正比例环带一致，再以 $V(0,y)$ 加权积分即可。
