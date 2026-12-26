# 在真实开路上逐步换色的对数代价

研究推导，待复核。使用[两端的凸函数](perspective.md)的零场有限 $O(4)$ 图，$x\ne y$，$m,q$ 为一次与二次球谐，$A_i=G_{xi},B_i=G_{yi},D_i=H_{yi}$，写 $u_i=A_i/B_i$。本页的 $u_i$ 是两点核之比，与弱场小参数不同。将凸函数公式中的每条有向边都读成一次真实开路通过，得到任意长度图上的熵恒等式。

## 各次经过带一份半径

从实配对的 $X_x X_y$ 插入抽取开路 $\gamma=(v_0=x,\ldots,v_n=y)$，其中 $X_i$ 在此句表示自旋第一坐标，闭圈权为四。按总质量 $m/4$ 归一。闭圈独立选均匀的一种坐标色。每个顶点有两份初始份额，分别属于两个平面，另给每一对实际配对一份份额，包含有外腿的配对。在该点按所有参数为一的 Dirichlet 律分一个单位，各点独立。闭圈所过的份额归到其所在平面。

在第 $l$ 个顶点后切开，$0\le l<n$，将开路上编号 $0,\ldots,l$ 的份额放进第一平面，$l+1,\ldots,n$ 的份额放进第二平面。记第一平面各处所得总量为 $r^l$。于是所有表在每处都随 $l$ 不减。记开路、圈色和份额的共同平均为 $\mathbb E_\gamma$。有
$$
   \boxed{\quad
       m\mathbb E_\gamma
           \sum_{l:\ v_l=j,\ v_{l+1}=i} F(r^l)
               =K_{ij} E[A_jD_i F(r)]
      \quad}                                                        \tag{1}
$$
对每个非负半径测试 $F$ 成立，平行边按指定副本所属的底边计。全部开路份额放进第一平面或第二平面，所得表相对普通半径律的密度分别是 $2X/m,2Y/m$，其中 $X=G_{xy},Y=H_{xy}$。

确实切去一次指定方向的开路边，把前段两端换成 $z_x,\bar z_j$，后段两端换成 $\bar w_i,w_y$。只能在各自段内收缩，两个收缩各为二，原来的开路收缩为一。正好由 $m/4$ 到 $m$ 补回。反向由两条带标路接回一次指定边，副本选择数抵消阶乘，不会把一次经过换成访问指示。给定各块的配对数 $n_1,n_2$，两块的半径平方分配是 $\operatorname{Beta}(1+n_1,1+n_2)$，与上述份额合并相同。也可先固定两块半径再对各自圆周作实配对，每点的 Beta 积分和两个圆周分母恰合为原四维分母。这同时证明了半径测试下的式子及两端密度。

## 每个水平的通过

在第 $l$ 步用**同一张** $r^l$ 计算 $U_l=u_{v_l}(r^l)$ 和 $V_l=u_{v_{l+1}}(r^l)$。以 $b(s,t)$ 表示两数之间的开区间，不分次序。对几乎每个 $t>0$，
$$
 \boxed{\quad
 \frac m2\mathbb E_\gamma\sum_l
        \left|1-\frac t{U_l}\right|\mathbf1_{\{t\in b(U_l,V_l)\}}
   = E\left[Y\mathbf1_{\{u_x>t\}}
             -\big(X-t(2r_y-1)\big)\mathbf1_{\{u_y>t\}}\right].
        \quad}                                                      \tag{2}
$$
只要该水平未落在各处 $u_i$ 的原子上就可使用。确实把 $f(u)=(u-t)_+$ 用于[凸函数式 (4)](perspective.md#凸函数的边差)，测试取一。边端 $u_j,u_i$ 的凸性余项恰是 $|u_j-t|\mathbf1_{\{t\in b(u_j,u_i)\}}$。用 (1) 代入。分部可先对 $f$ 作凸光滑逼近，因 $f$ 的斜率有界，且 $B_i f(u_i)=(A_i-tB_i)_+$ 沿每一单坐标都为 Lipschitz，边界通量消失。

若沿任意图列 $m\to0,\ q\le C m^4$，则对 $m\ll t\ll m^{-3}$，即 $m/t\to0,\ tm^3\to0$，(2) 左边的**归一通过数**（不乘 $m/2$）趋于一。确实 $u_x=r_x/X,\ u_y=X/r_y$。由 $E[Y\mid r_x]=(1-r_x)m$ 和 $E XY=q/6$，对任意 $0<\delta\le1$ 有
$$
       E Y\mathbf1_{\{u_x\le t\}}\le m\delta+tq/(6\delta).
$$
由 $E[X^4\mid r_y]\le q r_y^2$ 得
$$
 \Pr(u_y>t)\le\int_0^1\min(1,q/(s^2t^4))\,ds\le2\sqrt q/t^2 .
$$
故 $E[X\mathbf1_{\{u_y>t\}}]\le C q^{5/8}t^{-3/2}$，所有误差为 $o(m)$。此处没有把 $r^l$ 换成整路的一张固定表。

## 全部水平的熵

将 (2) 乘 $dt/t$ 积分，对每步有
$$
          \int_{b(U,V)}\left|1-\frac tU\right|\frac{dt}t
                    = \frac VU-1-\log(V/U).
$$
右侧的端点项在下限趋零时用 $E X=E Y$ 消去共同的对数。$E[(2r_y-1)X/r_y]=0$，且 $E[Y\log r_x]=-3m/4,\ E[X\log r_y]=-m/4$，都由端点条件均值得到。有限图上取一条固定格路，用圆周三角乘积及单边下界，$|\log X|$ 至多为常数加有限个 $|\log r_i|$ 之和，各项可积。因此
$$
       \boxed{\quad
       \frac m2\,\mathbb E_\gamma\sum_l
        \left[\frac{V_l}{U_l}-1-\log\frac{V_l}{U_l}\right]
             = E[(X+Y)\log(1/X)]-m .
            \quad}                                                   \tag{3}
$$
按两份端点密度使用 Jensen，并用 $E X^4\le q/3$，得到
$$
     \mathbb E_\gamma\sum_l
        \left[\frac{V_l}{U_l}-1-\log\frac{V_l}{U_l}\right]
        \ge \log\frac{3m}{q}
             +\frac13\log\frac{3m}{2q}-2 .
$$
特别是 $q\lesssim m^4$ 时至少为 $4\log(1/m)-O(1)$。若能将这个代价一致控制到系数严格小于四，就排除了[真实球面前缀](physical.md#同阶序列)所需的饱和。当前只有恒等式和下界。

## 三枚荷把系数提高到六

在[真实前缀的同阶部分](physical.md#同阶序列)上还有三次球谐 $q_3\lesssim m^9$。这一信息使 (3) 的必要下界提高为
$$
           \boxed{\qquad \mathbb E_\gamma\sum_l
               \left[\frac{V_l}{U_l}-1-\log\frac{V_l}{U_l}\right]
                          \ge 6\log(1/m)-C .\qquad}                \tag{4}
$$
同时 (2) 的归一通过数趋一可扩展至 $m\ll t\ll m^{-5}$，仍排除水平原子。

确实令 $B=\langle z_x^2\bar z_y^2\mid r\rangle$，则 $X^4\le B$。两平面正交，$z^2 w$ 是三次调和多项式。故
$$
           E X^4 Y\le E B Y
                =q_3 E[r_y^2(1-r_y)]=q_3/12.
$$
交换两平面也成立。用 $\nu$ 表示密度 $2X/m$ 的律，则
$$
       E_\nu[3\log(1/X)+\log(1/Y)]\ge\log(6m/q_3),\qquad
       E_\nu\log(1/X)\le\log(2/m).
$$
第一式对 $X^3 Y$ 用 Jensen，第二式可用相对熵非负。由对称，(3) 右侧乘 $2/m$ 是 $E_\nu[\log(1/X)+\log(1/Y)]-2$，减去两份上界即证 (4)。

对 (2)，在 $r_x\ge\delta$ 及 $Y\ge\delta m$ 处，$u_x\le t$ 要求 $X\ge\delta/t$。所以
$$
          E Y\mathbf1_{\{u_x\le t\}}
              \le 2m\delta+\frac{t}{\delta^4 m^3}E[X Y^4].
$$
第二项对固定 $\delta$ 及 $t m^5\to0$ 为 $o(m)$。最后令 $\delta\downarrow0$ 即可。这里两种终端谱的作用不同，四次幂的尖锐级别单独不提供后一段水平。
