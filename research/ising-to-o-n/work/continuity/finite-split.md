# 有限距离的二荷分端上界

本页把[无穷背景的比较 (2)](../embedding/association/second-minimum.md#结论)用在有限外端。关键是[有限普通桥下界](../embedding/association/harmonic-bridge.md#结论)保证与同一远端传递时，只需剔除直径很小的例外集。与[高斯假设下的碰撞对角](../large-charge/collisionlimit.md)使用同一带荷开迹，以下不假设 Wick，不先固定两个尺度的比值。

## 记号与结论

取三维最近邻零场铁磁 XY 的自由态，固定 $\beta_\chi\le\beta\le\beta_m$。格点字母在磁矩 $c$ 中表示正单位荷。令
$$
 G_{ab}=c(a-b),\qquad K_{ab}=c(2a-2b),\qquad
 H_{ab}(y)=c(2y-a-b),\qquad d_y(a,b)=\frac{H_{ab}(y)}{G_{ya}G_{yb}}.
$$
记 $g(s)=G_{0,se_1},\ k(s)=K_{0,se_1},\ t_s=\sqrt{k(s)}/g(s)$。距离取最大范数。固定 $0<\lambda<3/2,D\ge1$，对二进半径 $s$ 称
$$
         \max_{r\le s,\ r\ {\rm 二进}}(r/s)^\lambda
                          r^{3/2}\sqrt{k(r)}
                         \le D s^{3/2}\sqrt{k(s)}
$$
为合格，半径至少为一。设 $s$ 合格，$|a-b|\le s$，$|y-a|\ge 100s$。对任意 $z$，包括 $z=y$，有
$$
 \boxed{\qquad
  c(a+b-y-z)\le \frac{C}{t_s}\left(
       \frac{G_{by}}{G_{ay}}H_{yz}(a)
       +\frac{G_{ay}}{G_{by}}H_{yz}(b)\right).
        \qquad}                                                     \tag{1}
$$
不要求 $y,z$ 的距离或它们到 $a,b$ 的距离在合格尺度上。常数只依赖温度、$\lambda,D$。尤其
$$
      d_y(a,b)\le \frac C{t_s}
             \left(\frac{K_{ay}}{G_{ay}^2}
                           +\frac{K_{by}}{G_{by}^2}\right).
                                                                    \tag{2}
$$
若 $R$ 也合格且 $cR\le |y-a|,|y-b|\le C'R$，则
$$
          \frac{H_{ab}(y)}{\sqrt{k(R)}g(R)}
                           \ \le\ C_{c,C'}\,\frac{t_R}{t_s}.          \tag{3}
$$
另由[三角式 (3)](../embedding/association/three-shell.md#不同根的一次损失)，(2) 的右侧也控制从 $y$ 发出的普通无穷臂的一访概率除以普通二点后，在 $a,b$ 的读数之差的绝对值。

## 同一个中间集

以下的交换不等式来自[差方向开迹反向](../large-charge/dipole.md)：
$$
 \begin{aligned}
   d_x(u,v)&\le d_x(u,y)+d_x(v,y),\\
   c(a+b-y-z)G_{uy}
        &\le c(a+u-y-z)G_{by}
                   +c(b+u-y-z)G_{ay}.                              \tag{4}
 \end{aligned}
$$
第二式取两份原表 $a+b-y-z,u-y$，差向为 $a+b-z-u$。将终止于 $u$ 的开迹反向，其起点只可能为 $a,b$。同点仍保留外腿标签。第一式也即[同号碰撞 (3)](../large-charge/collisionlimit.md#两条格点比较)。

取 $x_0\in\{a,b\}$ 使 $G_{x_0 y}$ 较大。可以取至少 $c_0s^3$ 个点 $u$，使
$$
       2s\le |u-a|,|u-b|\le 10s,\qquad
       G_{uy}\ge G_{x_0 y}.
$$
具体地，按带号坐标置换使 $y-x_0=(l,p,q)$，$l\ge99s$ 是最大坐标，$p,q\ge0$。在 $u-x_0$ 的第一坐标取 $4s$ 到 $5s$，另两坐标取 $0$ 到 $s$。相对 $y$ 的后两坐标绝对值若减小，就直接用[同侧比较](../infrared/scale.md)；若增大，则对应的 $p$ 或 $q$ 至多 $s$，把增量从第一坐标向它转移，即用面对角反射。共转移至多 $2s$，第一坐标再减到目标值。两步均使二点不减。

对 $x=a,b$，由[有限桥](../embedding/association/harmonic-bridge.md#结论)与[合格壳的磁核比较 (3)](../embedding/association/residence-power.md#结论)，若两个所取点距至少 $\epsilon s$，就有 $d_x(u,v)\ge c_\epsilon t_s$。由 (4) 第一式，$d_x(u,y)<c_\epsilon t_s/3$ 的例外点集直径小于 $\epsilon s$。固定充分小的 $\epsilon$，两次删去例外后仍留下一组 $E$，满足
$$
     |E|\ge c_0 s^3/2,\qquad
     d_x(u,y)\ge c t_s\quad(u\in E,\ x=a,b).                         \tag{5}
$$
这里先设 $s$ 充分大。有界 $s$ 时 (1) 可直接用[固定距离移荷](../embedding/energy.md#有界电荷的局部换位)，因为 $G_{ay}/G_{by}$ 也在两个正常数之间。

## 加权访问

分别取 $x=a,b$，在[任意整数背景](../switch/background.md#定理)取 $P=x-y$，令
$$
        L_{uv}=\frac{c(P+u-v)}{G_{xy}},\qquad
        Q_x(u)=\frac{L_{uz}}{L_{xz}}
              =\frac{c(x+u-y-z)}{H_{yz}(x)}.
$$
式 (5) 给 $L_{xu}=G_{xu}d_x(u,y)\ge c g(s)t_s$。在从 $x$ 到 $z$ 的实际开迹中，按 $1/L_{xu}$ 对 $E$ 上的不同访问点加权。用[一访与二访的 Cauchy 比较 (3)](../embedding/association/second-minimum.md#分端的一次及两次访问)，
$$
       \left(\sum_E Q_x(u)\right)^2
         \le 4\sum_{v\in E} \frac{Q_x(v)}{L_{xv}}
                        \sum_{u\in E}L_{uv}.
$$
由普通四点 Wick 上界，
$$
     \sum_{u\in E} L_{uv}
         \le X_{20s}+\frac{G_{xv}}{G_{xy}}\sum_E G_{uy}
         \le C g(s)\,\frac{\sum_E G_{uy}}{G_{xy}} .
$$
第二步用 $X_{20s}\lesssim s^3g(s)$ 及 $G_{uy}\ge G_{xy}$。这一步保留了同一个和 $\sum_E G_{uy}$，不需控制较远尺度的磁核变化。约去一份总和即得
$$
       \sum_E Q_x(u)\le \frac{C}{t_s G_{xy}}\sum_E G_{uy}.
$$
把 (4) 第二式对 $E$ 求和，应用两次此界，约去共同的正因子，证明 (1)。取 $z=y$ 并除以普通两腿得 (2)，再用大尺度的合格壳比较得 (3)。

以上也适用于 $a=b$。在 $R,s$ 均合格时，(3) 只控制三点归一比，不断言连续极限的对角等于同址格点值。若再假设一个合格的大尺度序列有磁 Wick 极限，跨越任意**固定**个二进尺度的相对界已有[连续碰撞判据](../large-charge/collisionlimit.md)。本页的有限距离不等式也适用于两尺度之比无界时及两处远腿不合并时。
