# 只有磁应力可见也能得到全荷严格凸性

**条件定理，研究推导待复核。** 在[两个守恒流的严格凸性](curvature.md)中，可以删去内部流可见性 $B_J>0$。即三维最近邻零场自由 XY 在 $\beta_\chi$ 的一条非高斯共形磁场子列，$1/2<h<1$，只再要求[四磁腿的应力系数](../stress/diagonal.md) $B>0$。则

$$
         \boxed{\qquad
           0<L_{k+1}+L_{k-1}-2L_k\le1
                              \quad(k\ge1).\qquad}                 \tag{1}
$$

各荷最低层是单重标量初级，与余谱的间隙至少为这处二阶差。未从格点证明 $B>0$。

取等的一阶形式在短碰撞时有两个用途。取外微分后的角二次项给第一角模的一阶微分方程，而与角度无关的部分要求这个角模不能太小。即使荷二端的首个三点系数消失，也可用[托勒密型下界及共同尺度选择](ptolemy.md)在同一列尺度上比较二者。

## 对称短边的读数

若 $B_J>0$ 已由[五次项](curvature.md#外微分的五次项)得证。假设 $B_J=0$ 并反设有第一个取等处。所有底层已有原子，采用[一阶形式 (2)](curvature.md#取等时的一阶形式)的记号 $d>0,\ f_M,u,v,A,\tau$。取该文对称短边 $z=e+\rho n,\ w=e-\rho n,\ c=n\cdot e$。写
$$
      q=2h,\quad y=L_2,\quad 1<q<y\le q+1<3,\qquad
      b=(f_M+u)/2,\qquad s=f_M-u .
$$
下标 $\mathrm{e,o}$ 表 $c$ 的偶奇部分。按[实色正性 (9)](color.md#从两枚重叠到一层的导数)，$s\ge0$，故 $|s_{\rm o}|\le s_{\rm e}$。一阶形式、它的外微分及对角值给

$$
 \begin{aligned}
    2b_{\rm e}s_{\rm e}-2 b_{\rm o}s_{\rm o}
                     +v_{\rm e}^2-v_{\rm o}^2 &= A^2,\\
    b_{\rm e}\mathrm ds_{\rm o}+s_{\rm e}\mathrm db_{\rm o}
     -b_{\rm o}\mathrm ds_{\rm e}-s_{\rm o}\mathrm db_{\rm e}
     +v_{\rm e}\mathrm dv_{\rm o}-v_{\rm o}\mathrm dv_{\rm e}
                        &=d\, A^2\,\mathrm d\tau,\\
     2(\mathrm db_{\rm e}\wedge\mathrm ds_{\rm o}
       +\mathrm ds_{\rm e}\wedge\mathrm db_{\rm o}
       +\mathrm dv_{\rm e}\wedge\mathrm dv_{\rm o})
                        &=d\,\mathrm d(A^2)\wedge\mathrm d\tau .
 \end{aligned}                                                       \tag{2}
$$

第二行取原一阶形式在 $c\mapsto-c$ 下的奇部，包含微分的变换。第三行也可直接对第二行取外微分。对角值和正性起初在两个有限端之间的小开片上获得，$s\ge0$ 在这里也适用。确实不放微扰窗时，在零与无穷远的两端近似上作实色近对并依次投影，对任意固定的两枚普通磁腿只用[分离配对](../stress/radial.md#两个任意径向态的分离配对)，正性保留。也可直接在有限端取任意两个分离探针，再用共形换图。映后的两端因子相同，因总能量为 $2L_k$。

## 所需的角余项

置 $l=-\log\rho$，撇号为 $\partial_l$。以下大、小量在固定内部紧角片上一致，并允许取一次 $\partial_l,\partial_c$。$O_*(\rho^\eta)$ 表示对每个 $\epsilon>0$ 都是 $O_\epsilon(\rho^{\eta-\epsilon})$。记 $P_j$ 为 Legendre 多项式。由[对称短边谱展开](curvature.md#唯一两种临界角项)，

$$
 \begin{aligned}
   b_{\rm e}&= b_0(l)+O(\rho^3),&
                 b_0&=1+O(\rho^y),\\
   b_{\rm o}&= b_1(l)c+o(\rho^4),&
                 b_1&=o(\rho^2),\\
   v_{\rm e}&= V(l)+g(l)P_2(c)+O(\rho^5),&
                 g&=\left(-16 B d/(3h)+o(1)\right)\rho^3,\\
   v_{\rm o}&= f(l)c+o(\rho^4),&
                 f&=o(\rho^2),\\
           A&=a(l)+o(\rho^3),&
                 a(l)&=A(\rho,0),\\
         \tau&=2\rho c+O(\rho^3).
 \end{aligned}                                                       \tag{3}
$$

说明三处改进。中性非真空的下界 $y$ 按[两条实际跨边](../endpoint/parity.md#中性底界)取得。该处的原格换向只需普通磁词，单端同号两腿的 $O(\rho^{y-q})$ 由径向荷二下界直接得到，故同样适用于这份子列。其次，奇部的能量二项由 $B_J=0$ 消失。最后，[两腿可见的守恒流](spin.md)排除了中性奇部能量四自旋三初级及同号两腿能量三自旋二初级。这两个投影也没有可见的后裔贡献。标量祖先须能量不超过一，不可能。中性奇部只能来自能量二的自旋一或能量三的自旋二初级，前者不可见，后者与反对称两腿的配对由交换性为零。同号两腿可能的祖先是自旋一，仍由同号交换消去。与两点词正交的初级之平移后裔仍正交，因为伴随降能作用在两点词上是位置微分。由强谱极限，得两处小量。$A$ 定义中的几何因子另有 $O(\rho^{y+2})=o(\rho^3)$ 的角修正。

取[短端阶与最优尺度 (3)–(4)](ptolemy.md#共同的对数尺度)，此处相应的函数为 $a(l)$，阶为 $\beta$，故
$$
       c_0\rho^{q+1}\le a(l)=O_*(\rho^\beta),
                   \qquad y\le\beta\le q+1<\min(3,y+1).
$$
在 $c=0$，(2) 第一行给 $|v_{\rm e}|\le a(l)$。因此 $|V(l)|\lesssim a(l)$，并有 $V=O_*(\rho^\beta)$。这些估计在允许任意小指数损失时对定阶导数成立，由[实段插值](ptolemy.md#共同的对数尺度)或谱展开。有界右半平面全纯性也由固定角模的谱展开得到。

## 由角差读一阶方程

写 $\Delta_c$ 表在两个固定且平方不同的 $c$ 值求差，均取在上述角片中。二形式用 $\mathrm dl\wedge\mathrm dc$ 的系数。先证明
$$
                     f,f'=O_*(\rho^{\beta+1}).                      \tag{4}
$$
第一次令 $\eta=\min(\beta,2)$。若 $\beta>2$，完成一次后再用 $\eta=\beta$。每次开始都有
$$
     v_{\rm o}=O_*(\rho^{\max(2,\eta)}),\qquad
     f,f'=o(\rho^2).
$$
第一次直接由 (3)，第二次将由第一次给出的 $O_*(\rho^3)$ 得到。

由 (2) 第一行，$|s_{\rm o}|\le s_{\rm e}$ 和 $b_{\rm e}\to1,\ b_{\rm o}\to0$ 给
$$
 \begin{aligned}
 s_{\rm e},s_{\rm o}&=O_*(\rho^{2\eta}),\\
 s_{\rm e}(l,c)-s_{\rm e}(l,0)
     &=O_*\!\left(\rho^{\eta+3}
                    +\rho^{2\max(2,\eta)}+\rho^{2\eta+2}\right)
          =O_*(\rho^{\eta+2}).
 \end{aligned}                                                       \tag{5}
$$
第一行的导数先用实段插值，所需高阶导数由磁腿间的缩放和固定空带一致有界。第二行在第一行基础上将 $s_{\rm e}$ 解出，$A^2,v_{\rm e}^2$ 的角差各至多 $O_*(\rho^{\eta+3})$，另两项分别来自 $v_{\rm o}^2$ 和 $b_{\rm o}s_{\rm o}$。第二行也控制 $\partial_c s_{\rm e}$。

还有一个用来除去 $b_0'$ 的较强角差，
$$
                         \Delta_c\partial_c s_{\rm o}=O(\rho^5).
                                                                    \tag{6}
$$
确实把 (2) 第二行取 $\mathrm dc$ 系数，解出 $b_{\rm e}\,\partial_c s_{\rm o}$。在 $A^2\partial_c\tau$ 中，$2\rho a(l)^2$ 不依赖 $c$，其余角差为 $O_*(\rho^{\eta+4}+\rho^{2\eta+3})$。在 $v_{\rm e}\partial_c v_{\rm o}$ 中，$V f$ 也与 $c$ 无关，余下至多 $O(\rho^5)$。$v_{\rm o}\partial_c v_{\rm e}$ 直接为 $O(\rho^5)$。$s_{\rm e}\partial_c b_{\rm o}$ 扣掉 $s_{\rm e}(l,0)b_1$ 后，以及 $b_{\rm o}\partial_c s_{\rm e}$ 和 $s_{\rm o}\partial_c b_{\rm e}$，均由 (5) 给 $O_*(\rho^{\eta+4}+\rho^{2\eta+3})$。这些指数都严格大于五。除以 $b_{\rm e}$ 时它自身的角差为 $O(\rho^3)$，分子的总量为 $O_*(\rho^{\eta+2})$。得 (6)。

对 (2) 第三行取 $\Delta_c$。各项如下。

* $\mathrm db_{\rm e}\wedge\mathrm ds_{\rm o}$ 的角差至多 $O(\rho^{y+5})+O_*(\rho^{2\eta+3})$，第一项用 (6)。
* $\mathrm ds_{\rm e}\wedge\mathrm db_{\rm o}$ 去掉只依赖 $l$ 的项以后，由 (3)、(5) 至多 $O_*(\rho^{\eta+4})$。
* $\mathrm d(A^2)\wedge\mathrm d\tau$ 中 $2\rho(a^2)'$ 不依赖 $c$，角差为 $O_*(\rho^{\eta+4}+\rho^{2\eta+3})$。
* $\mathrm dv_{\rm e}\wedge\mathrm dv_{\rm o}$ 中 $V'f$ 不依赖 $c$，含 $V'$ 的其它项至多 $|V'|o(\rho^4)$。自旋四以上的偶部至多给 $O(\rho^7)$，自旋二与自旋三以上的乘积同阶。只余
$$
       \Delta_c\big(g'f P_2(c)-gf' c P'_2(c)\big)
                      =\tfrac32\Delta_c(c^2)\,(g'f-2gf').
$$

所以
$$
             g'f-2gf'=O_*(\rho^{\eta+4}),\qquad
          (f/\sqrt{|g|})'=O_*(\rho^{\eta-1/2}).
$$
这里 $|g|\asymp\rho^3$ 是应力非零的用途。$f/\sqrt{|g|}\to0$，向无穷远积分得 $f=O_*(\rho^{\eta+1})$，代回也给 $f'$ 同阶。完成上述一次或两次步骤，得到 (4)。

## 同一列尺度上去掉损失

用 (4) 再看 (5)，现在可取
$$
        s_{\rm e},s_{\rm o}=O_*(\rho^{2\beta}),\qquad
     s_{\rm e}(l,c)-s_{\rm e}(l,0)=O_*(\rho^{\beta+3}).
$$
因此上节的角差估计，除 $|V'|o(\rho^4)$ 与 $A$ 的角余项以外，均严格高于 $\beta+4$。这里用
$$
      y+5>\beta+4,\qquad
          2\beta+3>\beta+4,\qquad 7>\beta+4 .
$$
$A$ 的角余项按 (3) 单独保留。于是存在 $\delta>0$ 使
$$
       |g'f-2g f'|
           \le o(\rho^4)\big(|V'|+|a|+|a'|\big)
                            +O(\rho^{\beta+4+\delta}).             \tag{7}
$$
这一式没有把 $V'$ 或 $a'$ 相对于函数本身作逐点有界的假设。

取[共同的对数尺度](ptolemy.md#共同的对数尺度) $l_i$，写 $a_i=a(l_i)$，$\rho_i=e^{-l_i}$。于是 $a_i=\rho_i^{\beta+o(1)}$，$a'(l_i)=(-\beta+o(1))a_i$。对固定 $1<\gamma<\beta$，取小的固定 $\kappa>0$，当 $l=l_i+x,\ 0\le x\le\kappa l_i$ 时有
$$
           |V'|+|a|+|a'|\lesssim a_i e^{-\gamma x}.
$$

将 (7) 除以 $2|g|^{3/2}$，可得
$$
        \left|(f/\sqrt{|g|})'(l_i+x)\right|
            \le o(1)\,a_i\rho_i^{-1/2}e^{-(\gamma-1/2)x}.
$$
右端小量对该区间一致。区间末端由 (4) 控制，
$$
     \left|(f/\sqrt{|g|})((1+\kappa)l_i)\right|
          \le \exp\big(-(\beta-1/2-o(1))(1+\kappa)l_i\big)
          =o(a_i\rho_i^{-1/2}).
$$
向回积分并代入 (7)，得到
$$
                  |f(l_i)|+|f'(l_i)|=o(a_i\rho_i).                 \tag{8}
$$

## 与标量读数矛盾

在 $l=l_i,\ c=0$ 取 (2) 的最后一行，这次不作角差。由 (3)、(8) 以及 $\beta<3$，
$$
             |\mathrm dv_{\rm e}|\lesssim a_i,\qquad
             |\mathrm dv_{\rm o}|=o(a_i\rho_i) .
$$
其余两个左项由 $s=O_*(\rho^{2\beta})$ 和 $\mathrm db=O(\rho^{\min(y,2)})$，也都是 $o(a_i^2\rho_i)$。但在 $c=0$ 处有 $\tau=0,\ \partial_c\tau=2\rho/(1+\rho^2)$，所以右边的系数为
$$
             d\,(a^2)'(l_i)\frac{2\rho_i}{1+\rho_i^2}
                       =(-4d\beta+o(1))\,a_i^2\rho_i .
$$
矛盾。由此排除第一个等号，(1) 的上界和各荷余谱界仍由[二阶行列式](determinant.md)给出。
