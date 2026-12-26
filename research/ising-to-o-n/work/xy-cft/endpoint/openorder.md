# 任意共同势下的开迹三标次序

**研究推导，待复核。** 沿用[整程加势的有序两标](opendose.md)全部条件和记号。无接触的磁四点 Wick 子列上，给开迹三枚位置指定先后，仍有
$$
    \boxed{\quad
      \int e^{-L(h)} I(dx\,dy\,dz)\,d\mu
           =\tfrac18 F(x) B(x,y) B(y,z) J(z)\,dx\,dy\,dz .
         \quad}                                                     \tag{1}
$$
$B=(I+ch/2)^{-1}c$，$F=Bf,\ J=Bg$。这里 $s<t<u$ 按盒内定标时间。给定 $h$ 以后可对其求任意多次单侧导数，因而还允许其余标记不指定次序。没有分别给四个时间段指定不同的势。

## 在时钟后先消去同端项

记现态开迹积分为 $E^K_{fg}$，并用[可用位置](opendose.md#时钟之后的现态)和归一化 $N,X,d,k,u,v$。取三个互有正间隙的盒放置 $x,y,z$。在任意现态都可作[三标的分段反向及删序交换 (2)–(3)](openthree.md#中点两侧不分方向)，得
$$
 \begin{aligned}
    8 E^K_{fg}[I(x,y,z)+I(z,y,x)]
       &= H_{fy;xz} H_{xz;yg} - R(x;y,z)-R(z;y,x),\\
     R(x;y,z)
       &=2\int T_z^\circ K^\circ_{fx} K^\circ_{xg}\,d\nu^K_{yy}.
                                                                    \tag{2}
 \end{aligned}
$$
$H$ 为现态有向四点。$\nu^K_{yy}$ 是时钟后从 $y$ 至 $y$ 的根闭迹，$T_z^\circ$ 是该圈在 $z$ 的绝对时间，$K^\circ$ 是再删掉它的核。反向后的物理荷为 $P+a+y-x-z,-P+b+y-x-z$，故第二个 $H$ 要对调正负端。只在一枚标记上走开迹的项，用同一删序交换，因它对任意背景成立。

由非负四点缺损，(2) 中两四点之积除以 $X^2d^2$ 后不超过
$$
 \begin{aligned}
       &(u_x k_{yz}+u_z k_{yx})(k_{xy}v_z+k_{zy}v_x)\\
       &\qquad=u_x k_{xy} k_{yz}v_z+u_z k_{zy} k_{yx}v_x
           +u_x v_x k_{yz} k_{zy}+u_z v_z k_{yx} k_{xy}.              \tag{3}
 \end{aligned}
$$
以下在可用 $x,y,z$ 上，对任意非负连续乘积测试积分，包含时钟平均，每点按 $1/N$ 计。则
$$
             \frac{R(x;y,z)}{X^2d^2}
                    \ \ge\ u_x v_x k_{yz}k_{zy}-o(1)                 \tag{4}
$$
按上述积分意义成立。因而能在取极限以前消去 (3) 后两项。

记
$$
          U_{xy}=(K^\circ_{fx}-K_{fx})/X,\qquad
          V_{xy}=(K^\circ_{xg}-K_{xg})/X .
$$
在可用 $x,y$ 上，按[删路行平方](../separated/terminal.md#精确均值和平方)，
$$
 \begin{aligned}
     &\mathbb E\int_{\rm 可用} dx\,dy
           \int (U_{xy}^2+V_{xy}^2)\,d\nu^K_{yy}\\
       &\qquad\le \frac d2\,\mathbb E\int_{\rm 可用} dx\,dy
         \left(k_{yx}\frac{W_{ff;yx}}{X^2}
                     +k_{xy}\frac{W_{yx;gg}}{X^2}\right)=o(d).       \tag{5}
 \end{aligned}
$$
对转置的一行同时将角方向和背景反号。两个缺损除以 $X^2$ 后在可用处有界，且由[缺损生存律](../separated/erasure.md#同一个缺损的生存律)在联合一阶下趋零。$k_{xy},k_{yx}$ 在分离盒上有二阶界，故得到末步。

对放置 $z$ 的盒 $D_z$，另有
$$
      \mathbb E\int \left(\frac1X\sum_{z\in R D_z}T_z^\circ\right)^2
                        d\nu^K_{yy}\le C d .                        \tag{6}
$$
先对时钟平均，由[删圈换序](../separated/erasure.md#删圈与改变初始荷)这是原图 $y$ 根闭迹乘整程势后的读数，去掉势便是[根闭迹二访 (4)](openthree.md#把一枚闭圈先删)的上界。这里没有在带背景的现态使用零场二访界。

在 (2) 的 $R$ 中，$K^\circ_{fx}/X,K^\circ_{xg}/X$ 的乘积至少为 $u_x v_x-C_M(|U_{xy}|+|V_{xy}|)$，因两者非负且原来的 $u_x,v_x$ 可用。误差对 $z$ 求和后放开其可用限制，由 (5)、(6) 和 Cauchy 至多付
$$
        C_M d^{-1}\sqrt{o(d)\,O(d)}=o(1).
$$
余下的常数项用 $2\int T_z^\circ\,d\nu^K_{yy}=K_{yz}K_{zy}$。这就证明了 (4)，包括 $z$ 的可用限制。交换 $x,z$ 也是如此。

## 保留开链

(3) 前两项在可用位置按通常的强收敛传递。说明第一项，先对 $x,z$ 各自作积分。设相应测试为 $\phi,\psi$。则
$$
      \int_{\rm 可用} \phi(x)u_x k_{xy}\,dx,\qquad
      \int_{\rm 可用} k_{yz}v_z\psi(z)\,dz
$$
在可用 $y$ 上分别按联合二阶趋于 $B(\phi F)(y), B(\psi J)(y)$。确实将 $u_x$ 在可用处换成 $F(x)$，并在这个积分中撤掉 $x$ 的可用限制，误差由分离处 $k_{xy}$ 的二阶界和有界系数依测度收敛先得一阶趋零。两项在可用 $y$ 上都一致有界，因 $u^0_y,v^0_y\le M$，故亦有二阶趋零。对 $z$ 同理。固定测试的二阶收敛用[有向核的行逼近 (2)](opendose.md#时钟之后的现态)，对有界可测目标如 $\phi F$ 可先按 Lebesgue 逼近或用 $F=cf-c(hF)/2$ 的连续代表。乘积于是可传递极限，最后撤掉 $y$ 的可用限制。

在 (2) 左侧先只读定标总时间有界的部分。落入不可用位置的任何一枚标记的质量都可忽略，由[可用位置的一访](opendose.md#时钟之后的现态)即可。故 (2)–(4) 的上界传到极限在所读三个盒内给出
$$
 \begin{aligned}
  8\int e^{-L(h)}[I(dx\,dy\,dz)+I(dz\,dy\,dx)]\,d\mu
     &\le [F(x)B(x,y)B(y,z)J(z)\\
     &\qquad+F(z)B(z,y)B(y,x)J(x)]\,dx\,dy\,dz .
 \end{aligned}
$$
已用非负性放开时间截断。三个中点的和由预解式对势求三次导数恰好取尽，故都相等。再把[两标次序差](opendose.md)对共同势在第三点求一次导数，得每一对位置次序符号的积分。按[三个符号向量](openthree.md#用另一层的单标记区分方向)线性独立即得到六个有向链。以占据无原子撤去分离，证得 (1)。
